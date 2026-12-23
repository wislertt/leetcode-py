from abc import ABC, abstractmethod
from collections.abc import Callable
from operator import add, mul, sub


class Node(ABC):
    @abstractmethod
    def evaluate(self) -> int:
        """Return the value of the expression tree rooted at this node."""


def _divide(dividend: int, divisor: int) -> int:
    # Truncate toward zero in exact integers: // floors, and int(a / b) goes through a float
    quotient = abs(dividend) // abs(divisor)
    return quotient if (dividend < 0) == (divisor < 0) else -quotient


class NumberNode(Node):
    def __init__(self, value: int) -> None:
        self.value = value

    def evaluate(self) -> int:
        return self.value


class OperatorNode(Node):
    def __init__(self, operation: Callable[[int, int], int], left: Node, right: Node) -> None:
        self.operation = operation
        self.left = left
        self.right = right

    def evaluate(self) -> int:
        return self.operation(self.left.evaluate(), self.right.evaluate())


# A new operator is one more entry here, with no change to any evaluate method
OPERATIONS: dict[str, Callable[[int, int], int]] = {"+": add, "-": sub, "*": mul, "/": _divide}


class TreeBuilder:
    # Time: O(n) to build from n tokens of bounded length, and O(n) for each evaluate call
    # Space: O(n) for the stack and the tree, and O(h) recursion in evaluate for height h
    def build_tree(self, postfix: list[str]) -> Node:
        stack: list[Node] = []
        for token in postfix:
            if token in OPERATIONS:
                right = stack.pop()
                left = stack.pop()
                stack.append(OperatorNode(OPERATIONS[token], left, right))
            else:
                stack.append(NumberNode(int(token)))
        return stack[-1]
