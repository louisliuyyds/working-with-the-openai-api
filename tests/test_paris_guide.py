import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import httpx
from openai import OpenAI

import paris_guide


class ParisGuideTests(unittest.TestCase):
    def test_cli_sends_the_full_conversation_and_prints_each_answer_once(self):
        requests = []
        answers = ("Example distance answer.", "Example location answer.", "Example artwork answer.")

        def respond(request):
            self.assertEqual(request.method, "POST")
            self.assertEqual(request.url.path, "/v1/chat/completions")
            requests.append(json.loads(request.content))
            return httpx.Response(
                200,
                json={
                    "id": "test-completion",
                    "object": "chat.completion",
                    "created": 0,
                    "model": "gpt-6-luna",
                    "choices": [{
                        "index": 0,
                        "finish_reason": "stop",
                        "message": {"role": "assistant", "content": answers[len(requests) - 1]},
                    }],
                },
            )

        http_client = httpx.Client(transport=httpx.MockTransport(respond))
        client = OpenAI(api_key="mock-key", http_client=http_client)
        output = io.StringIO()
        with (
            patch.dict("os.environ", {"OPENAI_API_KEY": "mock-key"}),
            patch("paris_guide.load_dotenv"),
            patch("paris_guide.OpenAI", return_value=client),
            redirect_stdout(output),
        ):
            self.assertEqual(paris_guide.main([]), 0)

        history = [{"role": "system", "content": paris_guide.SYSTEM_MESSAGE}]
        expected_output = []
        self.assertEqual(len(requests), 3)
        for request, question, answer in zip(requests, paris_guide.DEFAULT_QUESTIONS, answers):
            history.append({"role": "user", "content": question})
            self.assertEqual(request["messages"], history)
            self.assertEqual(request["model"], "gpt-6-luna")
            self.assertEqual(request["reasoning_effort"], "none")
            self.assertEqual(request["temperature"], 0.0)
            self.assertEqual(request["max_completion_tokens"], 100)
            history.append({"role": "assistant", "content": answer})
            expected_output.extend((f"Q: {question}", f"A: {answer}"))
        self.assertEqual(output.getvalue().splitlines(), expected_output)
