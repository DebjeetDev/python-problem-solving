"""
Practice 01: Numbers Above a Limit

Problem:
Given a list of integers and an integer called limit,
return a new list containing only numbers strictly greater
than limit.

Keep the numbers in their original order.
Keep duplicate values if they satisfy the condition.
Do not change the original list.

For an empty input list, return an empty list.

Example 1:
Input: numbers = [4, 10, 3, 10, 7], limit = 5
Output: [10, 10, 7]

Example 2:
Input: numbers = [-5, -1, 0, 2], limit = -1
Output: [0, 2]

Example 3:
Input: numbers = [2, 3], limit = 3
Output: []

Use a regular loop for this exercise, not a list comprehension.
"""


def number_above_limit(numbers: list[int], limit: int) -> list[int]:
    """return a new list containing only numbers strictly greater
    than limit."""
    result = []
    for number in numbers:
        if number > limit:
            result.append(number)
    return result


print(number_above_limit([4, 10, 3, 10, 7], 5))
print(number_above_limit([-5, -1, 0, 2], -1))
print(number_above_limit([2, 3], 3))
