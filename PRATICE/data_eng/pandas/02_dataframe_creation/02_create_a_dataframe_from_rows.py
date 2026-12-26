"""Create a DataFrame From Rows.

Section: 2. DataFrame Creation
Question #: 7
Description: Create a DataFrame using a two-dimensional numeric list and given column names.
Difficulty: Easy
Link: https://crackit.ai/problems/create-a-dataframe-from-rows/description/
Source: Sheet #8
"""

import pandas as pd

# Create a DataFrame from the numeric rows.
# Use the given column names and return the table values.


def create_dataframe_from_rows(data, columns):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    return df.to_numpy().tolist()


print(
    create_dataframe_from_rows(
        data=[
            [1, 2, 3],
            [2, 4, 6],
            [3, 6, 9],
            [4, 8, 12],
            [5, 10, 15],
            [6, 12, 18],
            [7, 14, 21],
            [8, 16, 24],
            [9, 18, 27],
            [10, 20, 30],
        ],
        columns=["A", "B", "C"],
    )
)
