"""Increase All Series Values.

Section: 1. Series Creation & Operations
Question #: 4
Description: Add a given number to every element of a Pandas Series.
Difficulty: Easy
Link: https://crackit.ai/problems/increase-all-series-values/description/
Source: Sheet #4
"""

import pandas as pd


def increase_series_values(nums, amount):
    df = pd.Series(nums)
    updated = df + amount
    return updated.tolist()


print(increase_series_values(nums=[1, 2, 3, 4, 5], amount=2))
