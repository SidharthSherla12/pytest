import pytest
import requests
from src.crypto import get_bitcoin_price


def test_get_bitcoin_price(monkeypatch):
    # 1. Define a fake response
    class MockResponse:
        def json(self):
            return {"data": {"amount": "50000.00"}}

    # 2. Define a fake 'get' function
    def mock_get(*args, **kwargs):
        return MockResponse()

    # 3. Use monkeypatch to replace 'requests.get' with our fake 'mock_get'
    monkeypatch.setattr(requests, "get", mock_get)

    # 4. Run the function - it now uses the fake data!
    price = get_bitcoin_price()

    assert price == 50000.00