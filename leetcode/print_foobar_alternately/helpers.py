from threading import Thread


def run_foo_bar(solution_class: type, n: int, bar_first: bool) -> str:
    foo_bar = solution_class(n)
    output: list[str] = []
    calls = [
        (foo_bar.foo, lambda: output.append("foo")),
        (foo_bar.bar, lambda: output.append("bar")),
    ]
    if bar_first:
        calls.reverse()
    threads = [Thread(target=method, args=(emit,), daemon=True) for method, emit in calls]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)
        assert not thread.is_alive(), "deadlock: a thread did not finish"
    return "".join(output)


def assert_foo_bar(result: str, expected: str) -> bool:
    assert result == expected
    return True
