import socket

import pytest
import requests


def test_a_remote_request_fails_the_test() -> None:
    with pytest.raises(pytest.fail.Exception, match=r"network connection to leetcode\.com"):
        requests.get("https://leetcode.com", timeout=1)


@pytest.mark.parametrize("method", ["connect", "connect_ex"])
def test_a_remote_address_fails_the_test(method: str) -> None:
    with (
        socket.socket() as client,
        pytest.raises(pytest.fail.Exception, match=r"network connection to 192\.0\.2\.1"),
    ):
        getattr(client, method)(("192.0.2.1", 443))


def test_a_local_connection_works() -> None:
    with socket.create_server(("127.0.0.1", 0)) as server:
        socket.create_connection(("localhost", server.getsockname()[1]), timeout=5).close()
