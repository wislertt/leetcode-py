def run_product_of_the_last_k_numbers(
    solution_class: type, operations: list[str], inputs: list[list[int]]
):
    stream = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "ProductOfNumbers":
            stream = solution_class()
            results.append(None)
        elif op == "add" and stream is not None:
            stream.add(args[0])
            results.append(None)
        elif op == "getProduct" and stream is not None:
            results.append(stream.get_product(args[0]))
    return results, stream


def assert_product_of_the_last_k_numbers(
    result: list[int | None], expected: list[int | None]
) -> bool:
    assert result == expected
    return True
