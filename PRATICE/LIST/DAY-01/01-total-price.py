"""
Practice 01: Total Price

Problem:
Given a list of integer prices, return their total.
For an empty list, return 0.

Example:
Input: [20, 10, 30]
Output: 60
"""


def total_price(prices: list[int]) -> int:
    """Return the sum of all prices in the list."""
    total = 0

    for price in prices:
        total = total + price

    return total


# Test cases
print(total_price([5, 2]))  # Expected: 7
print(total_price([]))  # Expected: 0
print(total_price([4, 4]))  # Expected: 8
