class Solution:
    # Time: O(n), suffix automaton over a fixed alphabet of 26 letters
    # Space: O(n)
    def count_distinct(self, s: str) -> int:
        transitions: list[dict[str, int]] = [{}]
        links = [-1]
        lengths = [0]
        last = 0
        total = 0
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
                if lengths[target] == lengths[state] + 1:
                    links[current] = target
                else:
                    clone = len(lengths)
                    transitions.append(transitions[target].copy())
                    links.append(links[target])
                    lengths.append(lengths[state] + 1)
                    while state != -1 and transitions[state].get(char) == target:
                        transitions[state][char] = clone
                        state = links[state]
                    links[target] = links[current] = clone
            total += lengths[current] - lengths[links[current]]
            last = current
        return total
