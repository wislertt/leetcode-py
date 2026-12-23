from __future__ import annotations


class NaryNode:
    def __init__(self, val: int = 0, children: list[NaryNode] | None = None) -> None:
        self.val = val
        self.children = children if children is not None else []


class Solution:
    # Time: O(n)
    # Space: O(n)
    def move_sub_tree(self, root: NaryNode, p: NaryNode, q: NaryNode) -> NaryNode:
        parent: dict[NaryNode, NaryNode] = {}
        stack = [root]
        while stack:
            node = stack.pop()
            parent.update(dict.fromkeys(node.children, node))
            stack.extend(node.children)

        if parent.get(p) is q:
            return root

        ancestor: NaryNode | None = q
        while ancestor is not None and ancestor is not p:
            ancestor = parent.get(ancestor)

        if ancestor is p:
            # q leaves the subtree first, then takes p's place
            parent[q].children.remove(q)
            if p is root:
                root = q
            else:
                siblings = parent[p].children
                siblings[siblings.index(p)] = q
        else:
            parent[p].children.remove(p)

        q.children.append(p)
        return root
