import os
from unittest.mock import patch

import requests

from ml_engine.llm.llm_client import OpenRouterClient


def create_client():
    with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}):
        return OpenRouterClient()


def test_timeout():
    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.requests.post",
        side_effect=requests.exceptions.Timeout
    ):
        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "timed out" in str(error).lower()
            print("PASSED: Timeout handled.")
        else:
            raise AssertionError("Timeout was not handled.")


def test_http_error():
    client = create_client()

    response = requests.Response()
    response.status_code = 429
    response._content = b"Rate limit exceeded"

    with patch(
        "ml_engine.llm.llm_client.requests.post",
        side_effect=requests.exceptions.HTTPError(response=response)
    ):
        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "429" in str(error)
            print("PASSED: HTTP rate-limit error handled.")
        else:
            raise AssertionError("HTTP error was not handled.")


def test_connection_error():
    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.requests.post",
        side_effect=requests.exceptions.ConnectionError
    ):
        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "connection error" in str(error).lower()
            print("PASSED: Connection error handled.")
        else:
            raise AssertionError("Connection error was not handled.")


def test_empty_choices():
    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.requests.post"
    ) as mock_post:

        mock_post.return_value.json.return_value = {
            "choices": []
        }

        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "no choices" in str(error).lower()
            print("PASSED: Empty choices handled.")
        else:
            raise AssertionError("Empty choices were not handled.")

        mock_post.return_value.raise_for_status.assert_called_once()


def test_empty_content():
    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.requests.post"
    ) as mock_post:

        mock_post.return_value.json.return_value = {
            "choices": [
                {
                    "message": {"content": ""},
                    "finish_reason": "stop"
                }
            ]
        }

        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "empty content" in str(error).lower()
            print("PASSED: Empty content handled.")
        else:
            raise AssertionError("Empty content was not handled.")


def test_truncated_response():
    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.requests.post"
    ) as mock_post:

        mock_post.return_value.json.return_value = {
            "choices": [
                {
                    "message": {"content": "Incomplete response"},
                    "finish_reason": "length"
                }
            ]
        }

        try:
            client.generate_response("test")
        except RuntimeError as error:
            assert "truncated" in str(error).lower()
            print("PASSED: Truncated response handled.")
        else:
            raise AssertionError("Truncated response was not handled.")


if __name__ == "__main__":
    test_timeout()
    test_http_error()
    test_connection_error()
    test_empty_choices()
    test_empty_content()
    test_truncated_response()

    print("\nALL SIX CLIENT FAILURE TESTS PASSED")

# TEST 7: RETRY SUCCEEDS
def test_retry_success():

    client = create_client()

    successful_response = requests.Response()
    successful_response.status_code = 200
    successful_response._content = b'{"choices": [{"message": {"content": "Success"}, "finish_reason": "stop"}]}'

    with patch(
        "ml_engine.llm.llm_client.time.sleep"
    ), patch(
        "ml_engine.llm.llm_client.requests.post",
        side_effect=[
            requests.exceptions.Timeout(),
            requests.exceptions.Timeout(),
            successful_response
        ]
    ) as mock_post:

        result = client.generate_response("test")

        assert result == "Success"
        assert mock_post.call_count == 3

    print("PASSED: Retry succeeded after two timeouts.")


# TEST 8: RETRIES EXHAUSTED
def test_retry_exhausted():

    client = create_client()

    with patch(
        "ml_engine.llm.llm_client.time.sleep"
    ), patch(
        "ml_engine.llm.llm_client.requests.post",
        side_effect=requests.exceptions.Timeout
    ) as mock_post:

        try:
            client.generate_response("test")

        except RuntimeError as error:
            assert "timed out" in str(error).lower()
            assert mock_post.call_count == 3

        else:
            raise AssertionError("Retry exhaustion was not handled.")

    print("PASSED: Client stopped after three attempts.")


test_retry_success()
test_retry_exhausted()

print("\nALL EIGHT CLIENT FAILURE AND RETRY TESTS PASSED")

