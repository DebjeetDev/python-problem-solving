"""Align and Add Two Series.

Section: 1. Series Creation & Operations
Question #: 5
Description: Add two Series using their index labels, treating missing values as zero.
Difficulty: Medium
Link: https://crackit.ai/problems/align-and-add-two-series/description/
Source: Sheet #6
"""

import pandas as pd


def align_and_add_series(first, first_labels, second, second_labels):
    # Write your code here
    se1 = pd.Series(first, index=first_labels)
    se2 = pd.Series(second, index=second_labels)
    result = se1.add(se2, fill_value=0)
    output = result.astype(int)
    return output


if __name__ == "__main__":
    first = [-5]
    first_labels = ["x"]
    second = [5]
    second_labels = ["y"]
    print(align_and_add_series(first, first_labels, second, second_labels))
