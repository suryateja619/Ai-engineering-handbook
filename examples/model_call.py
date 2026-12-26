"""Call a chat-completions-compatible model endpoint; no SDK is required."""

import argparse
import json
import os
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


def call_model(prompt, *, api_url, model, api_key=None):
    """Return actual text, finish reason and usage from the configured service."""
    url = urlsplit(api_url)
    if not url.hostname or (
        url.scheme != "https"
        and not (url.scheme == "http" and url.hostname in
                 {"localhost", "127.0.0.1", "::1"})
    ):
        raise ValueError("Use HTTPS or a local HTTP model endpoint")

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Answer in one short sentence."},
            {"role": "user", "content": prompt},
        ],
        "max_completion_tokens": 128,
        "stream": False,
    }
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    request = Request(api_url, data=json.dumps(payload).encode(),
                      headers=headers, method="POST")
    with urlopen(request, timeout=90) as response:
        result = json.load(response)
    choice = result["choices"][0]
    return {
        "text": choice["message"].get("content"),
        "finish_reason": choice.get("finish_reason"),
        "usage": result.get("usage"),  # None if the endpoint omits usage.
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", default="What is inference?")
    args = parser.parse_args()
    if not os.environ.get("LLM_API_URL") or not os.environ.get("LLM_MODEL"):
        parser.error("Set LLM_API_URL and LLM_MODEL before running.")
    result = call_model(
        args.prompt,
        api_url=os.environ["LLM_API_URL"],
        model=os.environ["LLM_MODEL"],
        api_key=os.getenv("LLM_API_KEY"),
    )
    print(json.dumps(result, indent=2))
