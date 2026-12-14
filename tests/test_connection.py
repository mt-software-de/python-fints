import pytest
import requests

from fints.connection import FinTSHTTPSConnection
from fints.exceptions import FinTSConnectionError


class DummyMessage:
    segments = []

    def print_nested(self, stream=None, **kwargs):
        pass

    def render_bytes(self):
        return b"dummy"


def test_send_wraps_transport_errors():
    connection = FinTSHTTPSConnection("https://example.invalid/fints")

    def raise_timeout(*args, **kwargs):
        raise requests.exceptions.Timeout("request timed out")

    connection.session.post = raise_timeout

    with pytest.raises(FinTSConnectionError) as excinfo:
        connection.send(DummyMessage())

    assert "request timed out" in str(excinfo.value)
    assert isinstance(excinfo.value.__cause__, requests.exceptions.Timeout)


@pytest.mark.parametrize("kwargs, timeout", [
    ({}, (10, 90)),
    ({"timeout": 30}, 30),
])
def test_send_timeout(kwargs, timeout):
    """A bank which does not answer does not block forever"""
    from fints.client import FinTS3PinTanClient

    client = FinTS3PinTanClient(
        "12345678", "test1", "1234", "https://example.invalid/fints",
        product_id="TEST-123", **kwargs,
    )
    sent = {}

    def post(*args, **kwargs):
        sent.update(kwargs)
        raise requests.exceptions.Timeout("request timed out")

    client.connection.session.post = post
    with pytest.raises(FinTSConnectionError):
        client.connection.send(DummyMessage())
    assert sent["timeout"] == timeout
