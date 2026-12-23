from collections import deque

from .solution import NaryNode


def _nary_from_list(vals: list[int | None]) -> dict[int, NaryNode]:
    """Build an n-ary tree from level-order form and return its nodes by value, root first."""
    root_val = vals[0]
    assert root_val is not None
    root = NaryNode(root_val)
    nodes = {root_val: root}
    queue = deque([root])
    node = root
    for val in vals[1:]:
        if val is None:
            node = queue.popleft()
        else:
            child = NaryNode(val)
            nodes[val] = child
            node.children.append(child)
            queue.append(child)
    return nodes


def _nary_to_list(root: NaryNode) -> list[int | None]:
    out: list[int | None] = [root.val, None]
    queue = deque([root])
    seen = {root.val}
    while queue:
        node = queue.popleft()
        for child in node.children:
            assert child.val not in seen, "the result is not a tree"
            seen.add(child.val)
            out.append(child.val)
            queue.append(child)
        out.append(None)
    while out[-1] is None:
        out.pop()
    return out


def run_move_sub_tree(solution_class: type, root_list: list[int | None], p: int, q: int):
    nodes = _nary_from_list(root_list)
    implementation = solution_class()
    return implementation.move_sub_tree(next(iter(nodes.values())), nodes[p], nodes[q])


def assert_move_sub_tree(result: NaryNode, expected_list: list[int | None]) -> bool:
    assert _nary_to_list(result) == expected_list
    return True
