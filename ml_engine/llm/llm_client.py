import os
import time
import requests

from dotenv import load_dotenv

load_dotenv()


class OpenRouterClient:

    def __init__(self):

        self.api_key = os.getenv("OPENROUTER_API_KEY")

        if not self.api_key:
            raise ValueError(
                "OPENROUTER_API_KEY not found in .env"
            )

        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.model = "openrouter/free"

        self.max_retries = 2
        self.retry_delay = 1

        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def generate_response(self, prompt):

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Return only the requested JSON. "
                        "Do not include explanations outside JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.2,
            "max_tokens": 8000,
        }

        for attempt in range(self.max_retries + 1):

            try:

                response = requests.post(
                    self.api_url,
                    headers=self.headers,
                    json=payload,
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()

                if "choices" not in result or not result["choices"]:
                    raise RuntimeError(
                        f"No choices returned by OpenRouter: {result}"
                    )

                choice = result["choices"][0]
                message = choice.get("message", {})
                content = message.get("content")
                finish_reason = choice.get("finish_reason")

                if finish_reason == "length":
                    raise RuntimeError(
                        "LLM response was truncated. "
                        f"Model: {result.get('model')}. "
                        f"Usage: {result.get('usage', {})}"
                    )

                if not content:
                    raise RuntimeError(
                        "LLM returned empty content. "
                        f"Finish reason: {finish_reason}. "
                        f"Model: {result.get('model')}. "
                        f"Usage: {result.get('usage', {})}"
                    )

                return content

            except requests.exceptions.Timeout:

                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * (2 ** attempt))
                    continue

                raise RuntimeError(
                    "OpenRouter request timed out after retries."
                )

            except requests.exceptions.ConnectionError as error:

                if attempt < self.max_retries:
                    time.sleep(self.retry_delay * (2 ** attempt))
                    continue

                raise RuntimeError(
                    f"Connection error after retries: {error}"
                )

            except requests.exceptions.HTTPError as error:

                status_code = (
                    error.response.status_code
                    if error.response is not None
                    else None
                )

                retryable_statuses = [429, 500, 502, 503, 504]

                if (
                    status_code in retryable_statuses
                    and attempt < self.max_retries
                ):
                    time.sleep(self.retry_delay * (2 ** attempt))
                    continue

                raise RuntimeError(
                    f"OpenRouter API error: {status_code} - "
                    f"{error.response.text if error.response is not None else error}"
                )

            except requests.exceptions.RequestException as error:

                raise RuntimeError(
                    f"OpenRouter request failed: {error}"
                )
