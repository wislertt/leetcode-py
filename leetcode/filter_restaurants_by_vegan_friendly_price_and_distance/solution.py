class Solution:
    # Time: O(n log n)
    # Space: O(n)
    def filter_restaurants(
        self, restaurants: list[list[int]], vegan_friendly: int, max_price: int, max_distance: int
    ) -> list[int]:
        kept = [
            (rating, restaurant_id)
            for restaurant_id, rating, vegan, price, distance in restaurants
            if vegan >= vegan_friendly and price <= max_price and distance <= max_distance
        ]
        kept.sort(reverse=True)
        return [restaurant_id for _, restaurant_id in kept]
