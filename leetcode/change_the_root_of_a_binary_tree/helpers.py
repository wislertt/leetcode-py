class ParentNode:
    def __init__(self, val: int) -> None:
        self.val = val
        self.left: ParentNode | None = None
        self.right: ParentNode | None = None
        self.parent: ParentNode | None = None


def build_parent_tree(vals: list[int | None]) -> dict[int, ParentNode]:
    v0 = vals[0]
    assert v0 is not None
    queue = [ParentNode(v0)]
    values = iter(vals[1:])
    for node in queue:
        for side in ("left", "right"):
            v = next(values, None)
            if v is not None:
                child = ParentNode(v)
                child.parent = node
                setattr(node, side, child)
                queue.append(child)
    return {node.val: node for node in queue}


def to_level_order(root: ParentNode) -> list[int | None]:
    result: list[int | None] = []
    queue: list[ParentNode | None] = [root]
    seen = {id(root)}
    for node in queue:
        if node is None:
            result.append(None)
            continue
        result.append(node.val)
        for child in (node.left, node.right):
            if child is not None:
                assert id(child) not in seen, f"node {child.val} is reachable twice"
                assert child.parent is node, f"wrong parent pointer on node {child.val}"
                seen.add(id(child))
            queue.append(child)
    while result and result[-1] is None:
        result.pop()
    return result


def run_flip_binary_tree(solution_class: type, root_list: list[int | None], leaf_val: int):
    nodes = build_parent_tree(root_list)
    root = next(iter(nodes.values()))
    implementation = solution_class()
    return implementation.flip_binary_tree(root, nodes[leaf_val])


def assert_flip_binary_tree(result: ParentNode, expected_list: list[int | None]) -> bool:
    assert result.parent is None, "the new root has a parent"
    assert to_level_order(result) == expected_list
    return True
