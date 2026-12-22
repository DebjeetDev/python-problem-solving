"""Access a Series Value by Label.

Section: 1. Series Creation & Operations
Question #: 3
Description: Return the value associated with a given index label in a Series.
Difficulty: Easy
Link: https://crackit.ai/problems/access-a-series-value-by-label/description/
Source: Sheet #3
"""

import pandas as pd


def access_series_value_by_label(nums, labels, target):
    # Write your code here
    df = pd.Series(nums, index=labels)
    return df.loc[target]


if __name__ == "__main__":
    print(
        access_series_value_by_label(
            nums=[5, -2, 5], labels=["x", "z", "y"], target="z"
        )
    )
