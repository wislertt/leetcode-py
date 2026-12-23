def run_stock_price_fluctuation(
    solution_class: type, operations: list[str], inputs: list[list[int]]
):
    stock = None
    results: list[int | None] = []
    for op, args in zip(operations, inputs, strict=True):
        if op == "StockPrice":
            stock = solution_class()
            results.append(None)
        elif op == "update" and stock is not None:
            stock.update(*args)
            results.append(None)
        elif stock is not None:
            results.append(getattr(stock, op)())
    return results, stock


def assert_stock_price_fluctuation(result: list[int | None], expected: list[int | None]) -> bool:
    assert result == expected
    return True
