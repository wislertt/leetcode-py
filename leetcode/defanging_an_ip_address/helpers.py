def run_defang_ip_addr(solution_class: type, address: str):
    implementation = solution_class()
    return implementation.defang_ip_addr(address)


def assert_defang_ip_addr(result: str, expected: str) -> bool:
    assert result == expected
    return True
