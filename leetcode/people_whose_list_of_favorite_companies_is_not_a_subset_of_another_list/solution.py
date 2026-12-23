class Solution:
    # n = people, m = total names over all lists, k = longest name length
    # Time: O(m * (k + n / w)) for w-bit words
    # Space: O(m * k + u * n / w) for u distinct companies, plus O(n) output
    def people_indexes(self, favorite_companies: list[list[str]]) -> list[int]:
        fans: dict[str, int] = {}
        for person, companies in enumerate(favorite_companies):
            for company in companies:
                fans[company] = fans.get(company, 0) | (1 << person)

        result: list[int] = []
        everyone = (1 << len(favorite_companies)) - 1
        for person, companies in enumerate(favorite_companies):
            supersets = everyone
            for company in companies:
                supersets &= fans[company]
            # Lists are distinct as sets, so any other superset is a proper one
            if supersets == 1 << person:
                result.append(person)
        return result
