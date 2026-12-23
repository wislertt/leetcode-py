class Solution:
    # Time: O(n), n = len(encoded_text)
    # Space: O(n)
    def decode_ciphertext(self, encoded_text: str, rows: int) -> str:
        cols = len(encoded_text) // rows
        chars = [
            encoded_text[row * (cols + 1) + start]
            for start in range(cols)
            for row in range(min(rows, cols - start))
        ]
        return "".join(chars).rstrip(" ")
