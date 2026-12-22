"""Create a Series With Custom Labels.

Section: 1. Series Creation & Operations
Question #: 2
Description: Create a Series using given values and custom index labels, and return its values and labels.
Difficulty: Easy
Link: https://crackit.ai/problems/create-a-series-with-custom-labels/description/
Source: Sheet #2
"""

import pandas as pd


def create_series_with_labels(nums, labels):
    df = pd.Series(nums, index=labels)
    return df


if __name__ == "__main__":
    print(create_series_with_labels(nums=[5, -2, 5], labels=["xyx", "z", "y"]))
