class Solution:
    # Time: O(1) - at most 11 months to add
    # Space: O(1)
    def day_of_year(self, date: str) -> int:
        year, month, day = map(int, date.split("-"))
        is_leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        month_days = (31, 29 if is_leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
        return sum(month_days[: month - 1]) + day
