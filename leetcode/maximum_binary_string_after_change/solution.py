class Solution:
    # Time: O(n)
    # Space: O(n)
    def maximum_binary_string(self, binary: str) -> str:
        first_zero = binary.find("0")
        if first_zero < 0:
            return binary
        # All zeros gather after the leading ones and merge into a single zero
        position = first_zero + binary.count("0") - 1
        return "1" * position + "0" + "1" * (len(binary) - position - 1)
