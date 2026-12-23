class Solution:
    # Time: O(n * m) expected, n names of length at most m
    # Space: O(n * m)
    def get_folder_names(self, names: list[str]) -> list[str]:
        next_suffix: dict[str, int] = {}
        result: list[str] = []
        for name in names:
            unique = name
            if name in next_suffix:
                k = next_suffix[name]
                while (unique := f"{name}({k})") in next_suffix:
                    k += 1
                next_suffix[name] = k + 1
            next_suffix[unique] = 1
            result.append(unique)
        return result
