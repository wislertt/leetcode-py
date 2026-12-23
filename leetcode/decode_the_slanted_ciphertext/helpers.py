def run_decode_ciphertext(solution_class: type, encoded_text: str, rows: int):
    implementation = solution_class()
    return implementation.decode_ciphertext(encoded_text, rows)


def assert_decode_ciphertext(result: str, expected: str) -> bool:
    assert result == expected
    return True
