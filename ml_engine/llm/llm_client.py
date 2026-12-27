
import os
import requests

from dotenv import load_dotenv

load_dotenv()


class OpenRouterClient:

    def __init__(self):

        self.api_key = os.getenv("OPENROUTER_API_KEY")

        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY not found in .env")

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
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3,
            "max_tokens": 1000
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

            return result["choices"][0]["message"]["content"]

        except requests.exceptions.Timeout:
            raise RuntimeError("OpenRouter request timed out.")

        except requests.exceptions.HTTPError as error:
            raise RuntimeError(
                f"OpenRouter API error: {error.response.status_code} "
                f"- {error.response.text}"
            )

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Connection error: {error}")
