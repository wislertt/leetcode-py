from collections import OrderedDict


class AuthenticationManager:
    # Time: O(1)
    # Space: O(1)
    def __init__(self, time_to_live: int) -> None:
        self.time_to_live = time_to_live
        # times only increase and the lifetime is fixed, so insertion order is expiry order
        self.expiry: OrderedDict[str, int] = OrderedDict()

    # Time: O(1) amortized
    # Space: O(n) for n unexpired tokens
    def generate(self, token_id: str, current_time: int) -> None:
        self._evict(current_time)
        self.expiry[token_id] = current_time + self.time_to_live

    # Time: O(1) amortized
    # Space: O(1)
    def renew(self, token_id: str, current_time: int) -> None:
        self._evict(current_time)
        if token_id in self.expiry:
            self.expiry[token_id] = current_time + self.time_to_live
            self.expiry.move_to_end(token_id)

    # Time: O(1) amortized
    # Space: O(1)
    def count_unexpired_tokens(self, current_time: int) -> int:
        self._evict(current_time)
        return len(self.expiry)

    def _evict(self, current_time: int) -> None:
        while self.expiry and next(iter(self.expiry.values())) <= current_time:
            self.expiry.popitem(last=False)
