from functools import wraps
from http import HTTPStatus
import json
import textwrap
import time
import requests
from datetime import datetime

import allure


def attach_to_allure(resp):
    content = resp.content or str(resp.__dict__)
    if resp.headers.get("Content-Type") == "image/png":
        allure.attach(content, name="image", attachment_type=allure.attachment_type.PNG)
    else:
        allure.attach(content, name=resp.request.url, attachment_type=allure.attachment_type.TEXT)


def debug_print(response: requests.Response):
    req_body = response.request.body
    if req_body:
        req_body = json.loads(req_body)

    try:
        res = json.dumps(response.json(), indent=4, ensure_ascii=False)
    except json.JSONDecodeError:
        res = response.text

    information = {
        'datetime': f"{datetime.now():%Y/%m/%d %H:%M:%S}",
        'request': f"[{response.request.method}] {response.request.url}",
        'headers': json.dumps(dict(response.request.headers), indent=4, ensure_ascii=False),
        'body': json.dumps(req_body, indent=4, ensure_ascii=False),
        'elapsed': f"{response.elapsed.total_seconds()} s",
        'status': response.status_code,
        'response': res
    }

    print(textwrap.dedent(
        """
        --------------------------------
        🐞 debug prints
        --------------------------------
        {content}
        --------------------------------
        """
    ).format(content=''.join([f"\n * {key}: {val}" for key, val in information.items()])))


def attach_response(func):
    """Decorator that attaches request/response to Allure and prints debug info."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        response = func(*args, **kwargs)
        # debug_print(response)
        attach_to_allure(response)
        return response
    return wrapper


class BaseAPI:
    def __init__(self, waiting_time: int = 5, retries: int = 3, retry_delay: float = 1.0):
        self.waiting_time = waiting_time
        self.retries = retries
        self.retry_delay = retry_delay

    @attach_response
    def send_request(self, url: str, method: str, **kwargs):
        return requests.Session().request(url=url, method=method, **kwargs)

    def send_request_for_json(self, url: str, method: str, **kwargs) -> dict:
        """Send request and return parsed JSON, with retry on decode failure.

        If the response is 200 but body is not valid JSON, it will retry
        up to self.retries times before raising the error.

        Returns:
            dict: Parsed JSON response.

        Raises:
            requests.exceptions.JSONDecodeError: If all retries fail to get valid JSON.
        """
        for attempt in range(1, self.retries + 1):
            response = self.send_request(url=url, method=method, **kwargs)
            try:
                return response.json()
            except requests.exceptions.JSONDecodeError:
                if attempt < self.retries and response.status_code == HTTPStatus.OK:
                    print(f"⚠️ Attempt {attempt}/{self.retries}: Response is not valid JSON (status={response.status_code}), retrying in {self.retry_delay}s...")
                    time.sleep(self.retry_delay)
                else:
                    print(f"❌ All {self.retries} attempts failed. Last response (status={response.status_code}): {response.text}")
                    raise

    @classmethod
    def _delete_none_values(cls, data: dict) -> dict:
        """Delete None values recursively from all of the dictionaries"""
        result = {}
        for k, v in data.items():
            if isinstance(v, dict):
                value = cls._delete_none_values(v)
                if value:
                    result[k] = value
            elif isinstance(v, (list, set, tuple)):
                result[k] = type(v)(cls._delete_none_values(value) if isinstance(value, dict) else value for value in v)
            elif v == "None" or v == "null":
                result[k] = None
            elif v is not None:
                result[k] = v
        return result
