class Solution:
    # Time: O(n)
    # Space: O(n)
    def longest_repeating_substring(self, s: str) -> int:
        # Suffix automaton: a state is a suffix link target only if its substrings repeat
        transitions: list[dict[str, int]] = [{}]
        links = [-1]
        lengths = [0]
        last = 0
        longest = 0

        for char in s:
            current = len(lengths)
            transitions.append({})
            links.append(0)
            lengths.append(lengths[last] + 1)

            state = last
            while state != -1 and char not in transitions[state]:
                transitions[state][char] = current
                state = links[state]

            if state != -1:
                target = transitions[state][char]
                if lengths[target] != lengths[state] + 1:
                    clone = len(lengths)
                    transitions.append(transitions[target].copy())
                    links.append(links[target])
                    lengths.append(lengths[state] + 1)
                    links[target] = clone
                    while state != -1 and transitions[state].get(char) == target:
                        transitions[state][char] = clone
                        state = links[state]
                    target = clone
                links[current] = target

            longest = max(longest, lengths[links[current]])
            last = current

        return longest
