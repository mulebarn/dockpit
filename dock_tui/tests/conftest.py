import pytest

from test_app import make_client


@pytest.fixture
def fake_client():
    """Return an isolated fake Docker client for unit-level tests."""
    return make_client()