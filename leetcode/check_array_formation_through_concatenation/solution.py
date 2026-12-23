class Solution:
    # Time: O(n) for n = len(arr): map the pieces, then compare each element once
    # Space: O(n) for the map and the slices of arr
    def can_form_array(self, arr: list[int], pieces: list[list[int]]) -> bool:
        starts = {piece[0]: piece for piece in pieces}
        i = 0
        while i < len(arr):
            piece = starts.get(arr[i])
            if piece is None or arr[i : i + len(piece)] != piece:
                return False
            i += len(piece)
        return True
