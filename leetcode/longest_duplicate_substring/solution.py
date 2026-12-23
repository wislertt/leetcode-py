class Solution:
    # Suffix automaton: after adding s[i], the suffix link of the newest state gives
    # the longest suffix of s[:i + 1] that also ends at an earlier position
    # Time: O(n)
    # Space: O(n)
    def longest_dup_substring(self, s: str) -> str:
        transitions: list[dict[str, int]] = [{}]
        link = [-1]
        length = [0]
        last = 0
        best_len = best_end = 0

        for end, char in enumerate(s, start=1):
            current = len(length)
            transitions.append({})
            link.append(0)
            length.append(end)

            state = last
            while state != -1 and char not in transitions[state]:
                transitions[state][char] = current
                state = link[state]

            if state != -1:
                target = transitions[state][char]
                if length[target] != length[state] + 1:
                    clone = len(length)
                    transitions.append(transitions[target].copy())
                    link.append(link[target])
                    length.append(length[state] + 1)
                    link[target] = clone
                    while state != -1 and transitions[state].get(char) == target:
                        transitions[state][char] = clone
                        state = link[state]
                    target = clone
                link[current] = target

            last = current
            if length[link[current]] > best_len:
                best_len = length[link[current]]
                best_end = end

        return s[best_end - best_len : best_end]
