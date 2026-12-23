class Solution:
    # Time: O(n log n) to sort up to 2n endpoints, for n buildings
    # Space: O(n) for the endpoint deltas and the output
    def average_height_of_buildings(self, buildings: list[list[int]]) -> list[list[int]]:
        deltas: dict[int, tuple[int, int]] = {}
        for start, end, height in buildings:
            total, count = deltas.get(start, (0, 0))
            deltas[start] = (total + height, count + 1)
            total, count = deltas.get(end, (0, 0))
            deltas[end] = (total - height, count - 1)

        street: list[list[int]] = []
        total = count = previous = 0
        for position, (height_delta, count_delta) in sorted(deltas.items()):
            if count:
                average = total // count
                if street and street[-1][1] == previous and street[-1][2] == average:
                    street[-1][1] = position
                else:
                    street.append([previous, position, average])
            total += height_delta
            count += count_delta
            previous = position
        return street
