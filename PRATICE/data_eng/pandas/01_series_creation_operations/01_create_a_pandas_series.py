"""Create a Pandas Series.

Section: 1. Series Creation & Operations
Question #: 1
Description: Create a Pandas Series from a given list of numbers and return its values.
Difficulty: Easy
Link: https://crackit.ai/problems/create-a-pandas-series/description/
Source: Sheet #1
"""

import pandas as pd


def create_pandas_series(nums):
    df = pd.Series(nums)
    return df.tolist()


if __name__ == "__main__":
    print(create_pandas_series([10, 20, 30]))
