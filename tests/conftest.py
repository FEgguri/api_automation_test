import pytest

from core.api_client import APIClient


@pytest.fixture(scope="session")
def api_client() -> APIClient:
    return APIClient(base_url="https://jsonplaceholder.typicode.com")
