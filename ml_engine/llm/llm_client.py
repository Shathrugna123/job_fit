
import os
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
            "max_tokens": 4000,
            "reasoning": {
                "effort": "minimal"
            }
        }

        try:

            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=60
            )

            response.raise_for_status()

            result = response.json()

            # Check whether the API returned choices
            if "choices" not in result or not result["choices"]:
                raise RuntimeError(
                    f"No choices returned by OpenRouter: {result}"
                )

            choice = result["choices"][0]

            message = choice.get("message", {})

            content = message.get("content")

            finish_reason = choice.get("finish_reason")

            # Check for empty response
            if not content:
                raise RuntimeError(
                    "LLM returned empty content. "
                    f"Finish reason: {finish_reason}"
                )

            # Check for truncated response
            if finish_reason == "length":
                raise RuntimeError(
                    "LLM response was truncated because it "
                    "reached the token limit. Try a different model "
                    "or reduce the prompt length."
                )

            return content

        except requests.exceptions.Timeout:
            raise RuntimeError(
                "OpenRouter request timed out."
            )

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"OpenRouter API error: "
                f"{error.response.status_code} - "
                f"{error.response.text}"
            )

        except requests.exceptions.RequestException as error:
            raise RuntimeError(
                f"Connection error: {error}"
            )
