import re

from fints.client import FinTS3PinTanClient


def test_security_profile(fints_server):
    """The security profile of the signature matches the TAN method, like the
    one of the encryption: PIN:1 for the one step method, PIN:2 otherwise"""
    fints_client = FinTS3PinTanClient(
        '12345678',
        'test1',
        '1234',
        fints_server,
        product_id="TEST-123", product_version="1.2.3",
    )
    sent = []
    send = fints_client.connection.send

    def capture(message):
        sent.append(message.render_bytes())
        return send(message)

    fints_client.connection.send = capture
    with fints_client:
        fints_client.get_sepa_accounts()

    signatures = [
        re.search(rb"HNSHK:\d+:4\+PIN:(\d)\+(\d+)\+", message).groups()
        for message in sent
    ]
    assert (b'1', b'999') in signatures
    assert (b'2', b'942') in signatures
    assert all(
        version == (b'1' if function == b'999' else b'2')
        for version, function in signatures
    )
