import heapq
from collections import defaultdict


class FileSharing:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, m: int) -> None:
        del m
        self.next_id = 1
        self.free_ids: list[int] = []
        self.user_chunks: dict[int, set[int]] = {}
        self.chunk_owners: defaultdict[int, set[int]] = defaultdict(set)

    # Time: O(c + log u) for c owned chunks and u freed ids
    # Space: O(c)
    def join(self, owned_chunks: list[int]) -> int:
        if self.free_ids:
            user_id = heapq.heappop(self.free_ids)
        else:
            user_id = self.next_id
            self.next_id += 1
        self.user_chunks[user_id] = set(owned_chunks)
        for chunk_id in owned_chunks:
            self.chunk_owners[chunk_id].add(user_id)
        return user_id

    # Time: O(c + log u) for c owned chunks and u freed ids
    # Space: O(1)
    def leave(self, user_id: int) -> None:
        for chunk_id in self.user_chunks.pop(user_id):
            self.chunk_owners[chunk_id].remove(user_id)
        heapq.heappush(self.free_ids, user_id)

    # Time: O(k log k) for k owners of the chunk
    # Space: O(k) for the returned list
    def request(self, user_id: int, chunk_id: int) -> list[int]:
        owners = sorted(self.chunk_owners.get(chunk_id, ()))
        if owners:
            self.chunk_owners[chunk_id].add(user_id)
            self.user_chunks[user_id].add(chunk_id)
        return owners
