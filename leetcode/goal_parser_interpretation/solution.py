class Solution:
    # Time: O(n)
    # Space: O(n)
    def interpret(self, command: str) -> str:
        return command.replace("()", "o").replace("(al)", "al")
