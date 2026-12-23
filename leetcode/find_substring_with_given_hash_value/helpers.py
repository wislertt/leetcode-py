def run_sub_str_hash(
    solution_class: type, s: str, power: int, modulo: int, k: int, hash_value: int
):
    implementation = solution_class()
    return implementation.sub_str_hash(s, power, modulo, k, hash_value)


def assert_sub_str_hash(result: str, expected: str) -> bool:
    assert result == expected
    return True
