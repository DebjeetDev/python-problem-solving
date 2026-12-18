"""
Practice 04: Running Sum of 1d Array
LeetCode 1480

Problem:
Given a list of integers, return a list where each position
contains the sum of all input elements from the start
through that position.

For this practice, build a new result list.
Do not change the input list.

Example 1:
Input: [1, 2, 3, 4]
Output: [1, 3, 6, 10]

Example 2:
Input: [3, -1, 2]
Output: [3, 2, 4]

Constraints:
- The list contains between 1 and 1,000 elements.
- Values can be negative, zero, or positive.

Use a regular loop for this exercise.
"""


def abc(a: list[int]) -> list[int]:
    inital = 0
    result = []
    for num in a:
        inital = inital + num
        result.append(inital)
    return result


# ==================================================
# Practice 05: Build Array from Permutation
# LeetCode 1920
# ==================================================

"""
Problem:
Given a list nums, return a new list ans such that:

ans[i] = nums[nums[i]]

The list contains every integer from 0 to len(nums) - 1
exactly once, so every value is a valid index.

Do not change the input list.

Example:
Input: [0, 2, 1, 5, 3, 4]
Output: [0, 1, 2, 4, 5, 3]
"""
