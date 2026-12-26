"""Exercise real HTTP transport against a fake local endpoint, never a paid API."""

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from model_call import call_model


class ModelCallTests(unittest.TestCase):
    def setUp(self):
        self.received = []
        self.response = {
            "choices": [{"message": {"content": "Inference applies a model."},
                         "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 23, "completion_tokens": 5,
                      "total_tokens": 28},
        }
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                size = int(self.headers["Content-Length"])
                test.received.append((self.path, self.headers.get("Authorization"),
                                      json.loads(self.rfile.read(size))))
                body = json.dumps(test.response).encode()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/v1/chat/completions"

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def test_request_and_response(self):
        result = call_model("What is inference?", api_url=self.url,
                            model="test-model", api_key="fake-test-key")
        path, auth, payload = self.received[0]
        self.assertEqual(path, "/v1/chat/completions")
        self.assertEqual(auth, "Bearer fake-test-key")
        self.assertEqual(payload["model"], "test-model")
        self.assertEqual(payload["messages"][1]["content"], "What is inference?")
        self.assertEqual(payload["max_completion_tokens"], 128)
        self.assertFalse(payload["stream"])
        self.assertEqual(result["text"], "Inference applies a model.")
        self.assertEqual(result["finish_reason"], "stop")
        self.assertEqual(result["usage"]["total_tokens"], 28)

    def test_changed_prompt_and_missing_usage(self):
        del self.response["usage"]
        result = call_model("Explain with pizza.", api_url=self.url, model="test-model")
        _, auth, payload = self.received[0]
        self.assertIsNone(auth)
        self.assertEqual(payload["messages"][1]["content"], "Explain with pizza.")
        self.assertIsNone(result["usage"])

    def test_insecure_remote_url_rejected(self):
        with self.assertRaises(ValueError):
            call_model("Example", api_url="http://example.org/v1/chat/completions",
                       model="test-model", api_key="fake-test-key")
