def run_bitset(solution_class: type, operations: list[str], inputs: list[list[int]]):
    bitset = None
    results: list[bool | int | str | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "Bitset":
            bitset = solution_class(args[0])
            results.append(None)
            continue
        assert bitset is not None
        if op == "fix":
            bitset.fix(args[0])
            results.append(None)
        elif op == "unfix":
            bitset.unfix(args[0])
            results.append(None)
        elif op == "flip":
            bitset.flip()
            results.append(None)
        elif op == "all":
            results.append(bitset.all())
        elif op == "one":
            results.append(bitset.one())
        elif op == "count":
            results.append(bitset.count())
        else:
            results.append(bitset.to_string())
    return results, bitset


def assert_bitset(
    result: list[bool | int | str | None], expected: list[bool | int | str | None]
) -> bool:
    assert result == expected
    return True
