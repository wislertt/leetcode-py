from collections import Counter


class Solution:
    # n = features, L = feature length, R = total characters in responses
    # Time: O(R + n * L + n log n)
    # Space: O(R + n)
    def sort_features(self, features: list[str], responses: list[str]) -> list[str]:
        popularity: Counter[str] = Counter()
        for response in responses:
            popularity.update(set(response.split()))
        return sorted(features, key=lambda feature: -popularity[feature])
