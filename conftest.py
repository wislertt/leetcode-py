import socket
from collections.abc import Iterator
from ipaddress import ip_address
from typing import Any

import pytest


def _refuse_remote(host: str | None) -> None:
    if host in (None, "", "localhost"):
        return
    try:
        is_local = ip_address(host).is_loopback
    except ValueError:
        is_local = False
    if not is_local:
        # pytest.fail raises a BaseException, so the CLI's `except Exception` cannot hide it
        pytest.fail(
            f"this test opened a network connection to {host}. Tests run without the network: "
            "use a saved response, or check the real site in scripts/check_live_scrape.py"
        )


@pytest.fixture(scope="session", autouse=True)
def refuse_network() -> Iterator[None]:
    real_getaddrinfo = socket.getaddrinfo
    real_connect = socket.socket.connect
    real_connect_ex = socket.socket.connect_ex

    def getaddrinfo(host: str | None, *args: Any, **kwargs: Any) -> Any:
        _refuse_remote(host)
        return real_getaddrinfo(host, *args, **kwargs)

    def connect(self: socket.socket, address: Any) -> None:
        if isinstance(address, tuple):
            _refuse_remote(address[0])
        real_connect(self, address)

    def connect_ex(self: socket.socket, address: Any) -> int:
        if isinstance(address, tuple):
            _refuse_remote(address[0])
        return real_connect_ex(self, address)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(socket, "getaddrinfo", getaddrinfo)
        patch.setattr(socket.socket, "connect", connect)
        patch.setattr(socket.socket, "connect_ex", connect_ex)
        yield
