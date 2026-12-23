from .solution import PolyNode


def _build_poly(terms: list[list[int]]) -> PolyNode | None:
    head: PolyNode | None = None
    for coefficient, power in reversed(terms):
        head = PolyNode(coefficient, power, head)
    return head


def _serialize_poly(head: PolyNode | None) -> list[list[int]]:
    terms: list[list[int]] = []
    while head is not None:
        terms.append([head.coefficient, head.power])
        head = head.next
    return terms


def run_add_poly(solution_class: type, poly1: list[list[int]], poly2: list[list[int]]):
    implementation = solution_class()
    result = implementation.add_poly(_build_poly(poly1), _build_poly(poly2))
    return _serialize_poly(result)


def assert_add_poly(result: list[list[int]], expected: list[list[int]]) -> bool:
    assert result == expected
    return True
