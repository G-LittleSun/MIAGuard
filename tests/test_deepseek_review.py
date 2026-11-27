import importlib.util
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "deepseek_review.py"
spec = importlib.util.spec_from_file_location("deepseek_review", SCRIPT)
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


@pytest.fixture
def gateway(monkeypatch):
    calls = []
    replies = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            calls.append((self.path, self.headers["Authorization"], body))
            status, content = replies.pop(0)
            self.send_response(status)
            if status == 307:
                self.send_header("Location", "/redirected")
            self.end_headers()
            self.wfile.write(json.dumps(content).encode())

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        monkeypatch.setattr(review, "BASE_URL", f"http://127.0.0.1:{server.server_port}/v1")
        worker = threading.Thread(target=server.serve_forever)
        worker.start()
        try:
            yield calls, replies
        finally:
            server.shutdown()
            worker.join()


def completion(content):
    return {"model": "served-alias", "choices": [
        {"finish_reason": "stop", "message": {"content": content}}
    ]}


def test_check_success_and_reflected_secret(tmp_path, monkeypatch, gateway, capsys):
    _, replies = gateway
    key = tmp_path / "local.key"
    key.write_text("local-test-secret", encoding="ascii")
    monkeypatch.setattr(review, "KEY_FILE", key)
    replies.extend([(200, completion("OK")), (200, completion("local-test-secret"))])
    assert review.main(["check"]) == 0
    assert review.main(["check"]) == 1
    captured = capsys.readouterr()
    assert "local-test-secret" not in captured.out + captured.err


def test_batch_resumes_only_matching_successes(tmp_path, monkeypatch, gateway):
    calls, replies = gateway
    key_file = tmp_path / "sample.key"
    key_file.write_text("test-key", encoding="utf-8")
    monkeypatch.setattr(review, "KEY_FILE", key_file)
    tasks = tmp_path / "tasks.jsonl"
    rows = [{"review_id": x, "query": "问题", "source": "来源"} for x in ["one", "two"]]
    tasks.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf-8")
    rubric = tmp_path / "rubric.txt"
    rubric.write_text("核对答案与原文。", encoding="utf-8")
    out = tmp_path / "results"
    args = ["batch", "--input", str(tasks), "--rubric-file", str(rubric), "--output-dir", str(out)]
    good = completion(json.dumps({"decision": "accept", "reason": "有证据。"}))
    replies.extend([(200, good), (200, completion("bad JSON"))])
    assert review.main(args) == 1
    assert len(list(out.glob("*.json"))) == 1
    replies.append((200, good))
    assert review.main(args) == 0
    assert len(calls) == 3
    path, auth, payload = calls[0]
    assert (path, auth, payload["model"]) == ("/v1/chat/completions", "Bearer test-key", "deepseek-v4.1-flash")
    assert json.loads(payload["messages"][1]["content"]) == {"source": "来源", "query": "问题"}
    record = json.loads(next(out.glob("*.json")).read_text(encoding="utf-8"))
    assert record["reviewer_type"] == "model" and record["review"]["decision"] == "accept"
    assert record["response_model"] == "served-alias"
    rubric.write_text("新规则", encoding="utf-8")
    assert review.main(args) == 1 and len(calls) == 3


def test_key_and_http_errors_do_not_print_secrets(tmp_path, monkeypatch, gateway, capsys):
    calls, replies = gateway
    key_file = tmp_path / "local.key"
    monkeypatch.setattr(review, "KEY_FILE", key_file)
    assert review.main(["check"]) == 1
    key_file.write_text("\n", encoding="utf-8")
    assert review.main(["check"]) == 1
    assert not calls
    key_file.write_text("secret-for-test", encoding="utf-8")
    for status in (307, 401):
        replies.append((status, {"error": "secret-for-test"}))
        assert review.main(["check"]) == 1
    captured = capsys.readouterr()
    assert "secret-for-test" not in captured.out + captured.err
    assert len(calls) == 2 and all(c[0] == "/v1/chat/completions" for c in calls)


@pytest.mark.parametrize("extra", [{"review_id": "a", "source": "duplicate"},
                                   {"review_id": "b", "source": "s", "membership_label": True}])
def test_batch_validates_all_tasks_before_sending(tmp_path, monkeypatch, gateway, extra):
    calls, _ = gateway
    key = tmp_path / "local.key"
    key.write_text("test-key", encoding="ascii")
    monkeypatch.setattr(review, "KEY_FILE", key)
    tasks = tmp_path / "tasks.jsonl"
    tasks.write_text("\n".join(map(json.dumps, [{"review_id": "a", "source": "s"}, extra])))
    rubric = tmp_path / "rule.txt"
    rubric.write_text("Review this source.")
    args = ["batch", "--input", str(tasks), "--rubric-file", str(rubric), "--output-dir", str(tmp_path / "out")]
    assert review.main(args) == 1
    assert not calls
