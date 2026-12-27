"""Exercise the live labs against a fake local endpoint, never a real model."""
import io
import json
import os
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch

import live_labs


def answer(content, **message):
    return {"choices": [{"message": {"role": "assistant", "content": content, **message}}]}


class LiveLabTests(unittest.TestCase):
    def setUp(self):
        self.received, self.replies = [], []
        test = self

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                size = int(self.headers["Content-Length"])
                test.received.append(json.loads(self.rfile.read(size)))
                reply = test.replies.pop(0)
                body = reply if isinstance(reply, bytes) else json.dumps(reply).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       kwargs={"poll_interval": .01}, daemon=True)
        self.thread.start()
        env = {"LLM_API_URL": f"http://127.0.0.1:{self.server.server_port}/v1",
               "LLM_MODEL": "test-model"}
        self.env = patch.dict(os.environ, env)
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def run_lab(self, lab, *args):
        with redirect_stdout(io.StringIO()):
            return lab(*args)

    def test_sample_sends_both_temperatures(self):
        self.replies = [answer("Bo"), answer("Bo"), answer("Ada"), answer("Max")]
        counts = self.run_lab(live_labs.sample, 2)
        self.assertEqual([r["temperature"] for r in self.received], [0, 0, 1.2, 1.2])
        self.assertEqual((len(counts[0]), len(counts[1.2])), (1, 2))

    def test_tool_result_is_correlated(self):
        call = {"id": "call_1", "type": "function",
                "function": {"name": "get_ticket", "arguments": '{"ticket_id":"T1"}'}}
        self.replies = [answer(None, tool_calls=[call]), answer("T1 is open.")]
        self.assertEqual(self.run_lab(live_labs.tools), "T1 is open.")
        result = self.received[1]["messages"][-1]
        self.assertEqual((result["role"], result["tool_call_id"]), ("tool", "call_1"))
        self.assertEqual(json.loads(result["content"])["status"], "open")

    def test_tool_arguments_are_checked(self):
        self.assertIn("error", live_labs.get_ticket('{"ticket_id":'))
        self.assertIn("error", live_labs.get_ticket('{"ticket_id":"T2"}'))

    def test_stream_reports_completion_and_usage(self):
        delta = lambda content, finish=None: {
            "choices": [{"delta": {"content": content}, "finish_reason": finish}]}
        events = [delta("Hel"), delta("lo"), delta(None, "stop"),
                  {"choices": [], "usage": {"total_tokens": 9}}]
        body = "".join(f"data: {json.dumps(e)}\n\n" for e in events)
        self.replies = [(body + "data: [DONE]\n\n").encode()]
        result = self.run_lab(live_labs.stream)
        self.assertEqual((result["text"], result["usage"]["total_tokens"]), ("Hello", 9))
        self.assertTrue(result["complete"])

    def test_interrupted_stream_is_incomplete(self):
        event = {"choices": [{"delta": {"content": "Hel"}, "finish_reason": None}]}
        self.replies = [f"data: {json.dumps(event)}\n\n".encode()]
        self.assertFalse(self.run_lab(live_labs.stream)["complete"])

    def test_evaluate_counts_invalid_separately(self):
        self.replies = [answer("Access."), answer("hardware"), answer("unknown"), answer("admin")]
        self.assertEqual(self.run_lab(live_labs.evaluate), (3, 1))
