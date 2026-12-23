from collections import Counter


class Folder:
    def __init__(self) -> None:
        self.children: dict[str, Folder] = {}
        self.structure = 0  # 0 means no subfolders, which is never marked


class Solution:
    # n folders, p total names over all paths, name length at most 10
    # Time: O(p + n log n)
    # Space: O(p)
    def delete_duplicate_folder(self, paths: list[list[str]]) -> list[list[str]]:
        root = Folder()
        for path in paths:
            folder = root
            for name in path:
                if name not in folder.children:
                    folder.children[name] = Folder()
                folder = folder.children[name]

        ids: dict[tuple[tuple[str, int], ...], int] = {}
        counts: Counter[int] = Counter()

        # Parents come before their children, so the reverse order is bottom-up
        folders = [root]
        for folder in folders:
            folders.extend(folder.children.values())
        for folder in reversed(folders):
            if folder.children:
                key = tuple(sorted((name, c.structure) for name, c in folder.children.items()))
                folder.structure = ids.setdefault(key, len(ids) + 1)
                counts[folder.structure] += 1

        remaining: list[list[str]] = []
        stack: list[tuple[Folder, list[str]]] = [(root, [])]
        while stack:
            folder, prefix = stack.pop()
            for name, child in folder.children.items():
                if counts[child.structure] <= 1:
                    path = [*prefix, name]
                    remaining.append(path)
                    stack.append((child, path))
        return remaining
