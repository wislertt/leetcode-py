import pytest

from leetcode_py import logged_test

from .helpers import assert_defang_ip_addr, run_defang_ip_addr
from .solution import Solution


class TestDefangingAnIPAddress:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "address, expected",
        [
            ("1.1.1.1", "1[.]1[.]1[.]1"),
            ("255.100.50.0", "255[.]100[.]50[.]0"),
            ("0.0.0.0", "0[.]0[.]0[.]0"),
            ("255.255.255.255", "255[.]255[.]255[.]255"),
            ("127.0.0.1", "127[.]0[.]0[.]1"),
            ("192.168.1.1", "192[.]168[.]1[.]1"),
            ("10.0.0.255", "10[.]0[.]0[.]255"),
            ("8.8.4.4", "8[.]8[.]4[.]4"),
            ("1.22.133.4", "1[.]22[.]133[.]4"),
            ("172.16.254.3", "172[.]16[.]254[.]3"),
            ("125.147.232.80", "125[.]147[.]232[.]80"),
            ("189.40.149.71", "189[.]40[.]149[.]71"),
            ("49.92.67.64", "49[.]92[.]67[.]64"),
            ("50.100.207.132", "50[.]100[.]207[.]132"),
            ("164.217.130.190", "164[.]217[.]130[.]190"),
        ],
    )
    def test_defang_ip_addr(self, address: str, expected: str):
        result = run_defang_ip_addr(Solution, address)
        assert_defang_ip_addr(result, expected)
