class ThroneInheritance:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, king_name: str) -> None:
        self.king = king_name
        self.children: dict[str, list[str]] = {}
        self.dead: set[str] = set()

    # Time: O(1) amortized
    # Space: O(1) amortized
    def birth(self, parent_name: str, child_name: str) -> None:
        self.children.setdefault(parent_name, []).append(child_name)

    # Time: O(1) amortized
    # Space: O(1) amortized
    def death(self, name: str) -> None:
        self.dead.add(name)

    # Time: O(n) for n people ever born
    # Space: O(n)
    def get_inheritance_order(self) -> list[str]:
        order: list[str] = []
        stack = [self.king]
        while stack:
            person = stack.pop()
            if person not in self.dead:
                order.append(person)
            stack.extend(reversed(self.children.get(person, [])))
        return order
