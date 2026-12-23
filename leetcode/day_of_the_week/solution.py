class Solution:
    # Time: O(1)
    # Space: O(1)
    def day_of_the_week(self, day: int, month: int, year: int) -> str:
        names = ("Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
        # Zeller's congruence counts January and February as months 13 and 14 of the previous year
        if month < 3:
            month += 12
            year -= 1
        leap_days = year // 4 - year // 100 + year // 400
        return names[(day + 13 * (month + 1) // 5 + year + leap_days) % 7]
