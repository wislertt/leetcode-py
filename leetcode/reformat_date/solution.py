class Solution:
    MONTHS: tuple[str, ...] = (
        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec",
    )

    # Time: O(1)
    # Space: O(1)
    def reformat_date(self, date: str) -> str:
        day, month, year = date.split()
        return f"{year}-{self.MONTHS.index(month) + 1:02d}-{int(day[:-2]):02d}"
