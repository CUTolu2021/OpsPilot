from unittest.mock import Mock
from api_client import fetch_json
import requests
import pytest

def test_fetch_json_success(monkeypatch):
    # Arrange: create your fake response
    fake_response = Mock()

    fake_response.json.return_value = {
    "name": "OpsPilot"
}
    captured_request = {}
    # Define fake_get so it returns that response
    def fake_get(url, **kwargs):
        captured_request["url"] = url
        captured_request["options"] = kwargs
        return fake_response
    # Replace the actual requests.get
    monkeypatch.setattr("api_client.requests.get", fake_get)
    # Act: call fetch_json with a test URL
    response = fetch_json("https://example.com/api",params={
    "page": 2,
    "per_page": 5
})

    # Assert: check the returned data
    assert response == {
    "name": "OpsPilot"
}
    assert captured_request["options"]["timeout"] == 10
    assert captured_request["options"]["params"] == {
       "page": 2,
    "per_page": 5  
    }
    assert captured_request["url"] == "https://example.com/api"

def test_fetch_json_http_error(monkeypatch):
    fake_response = Mock()
    fake_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
    "404 Not Found",
    response=fake_response
)
    def fake_get(url, **kwargs):
        return fake_response
        # Replace the actual requests.get
    monkeypatch.setattr("api_client.requests.get", fake_get)
        # Act: call fetch_json with a test URL
    with pytest.raises(requests.exceptions.HTTPError):
        fetch_json("https://example.com/api",params={
        "page": 2,
        "per_page": 5
    })
    