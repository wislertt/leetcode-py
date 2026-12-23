from .solution import Node, NodeCopy


def _build_tree(nodes: list[list[int | None] | None]) -> Node | None:
    if not nodes:
        return None
    created: list[Node | None] = []
    for spec in nodes:
        if spec is None:
            created.append(None)
            continue
        val = spec[0]
        assert val is not None
        created.append(Node(val))
    present = [(node, spec) for node, spec in zip(created, nodes, strict=True) if node is not None]
    for k, (node, spec) in enumerate(present):
        if 2 * k + 1 < len(created):
            node.left = created[2 * k + 1]
        if 2 * k + 2 < len(created):
            node.right = created[2 * k + 2]
        random_index = spec[1] if spec is not None else None
        if random_index is not None:
            node.random = created[random_index]
    return created[0]


def _serialize_tree(root: NodeCopy | None) -> list[list[int | None] | None]:
    order: list[NodeCopy | None] = []
    queue: list[NodeCopy | None] = [root]
    for node in queue:
        order.append(node)
        if node is not None:
            assert isinstance(node, NodeCopy), "the copy must be made of NodeCopy nodes"
            queue.extend((node.left, node.right))
    while order and order[-1] is None:
        order.pop()
    index_by_id = {id(node): i for i, node in enumerate(order) if node is not None}
    result: list[list[int | None] | None] = []
    for node in order:
        if node is None:
            result.append(None)
            continue
        random_index = None if node.random is None else index_by_id[id(node.random)]
        result.append([node.val, random_index])
    return result


def run_copy_random_binary_tree(solution_class: type, nodes: list[list[int | None] | None]):
    implementation = solution_class()
    copied = implementation.copy_random_binary_tree(_build_tree(nodes))
    return _serialize_tree(copied)


def assert_copy_random_binary_tree(
    result: list[list[int | None] | None], expected: list[list[int | None] | None]
) -> bool:
    assert result == expected
    return True
