def run_build_array(solution_class: type, target: list[int], n: int):
    implementation = solution_class()
    return implementation.build_array(target, n)


def assert_build_array(result: list[str], expected: list[str], target: list[int], n: int) -> bool:
    # Any valid sequence is accepted, so replay it instead of comparing for equality
    assert len(result) == len(expected)
    stack: list[int] = []
    next_value = 1
    for operation in result:
        assert stack != target
        if operation == "Push":
            assert next_value <= n
            stack.append(next_value)
            next_value += 1
        else:
            assert operation == "Pop" and stack
            stack.pop()
    assert stack == target
    return True
