"""
Practice 03: Sum of Even Numbers

Problem:
Given a list of integers, return the sum of all even numbers.

An even number is divisible by 2 with no remainder.
Include negative even numbers and count each occurrence separately.
For an empty list, or a list with no even numbers, return 0.

Use a loop for this exercise rather than the built-in sum() function.

Example:
Input: [3, 4, -2, 7, 4]
Output: 6
Explanation: 4 + (-2) + 4 = 6
"""


def sum_even_numbers(numbers: list[int]) -> int:
    """Return the sum of the even numbers"""
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total = total + num
    return total


print(sum_even_numbers([]))
print(sum_even_numbers([1, 3, 5]))
print(sum_even_numbers([-4, 0, 2]))
