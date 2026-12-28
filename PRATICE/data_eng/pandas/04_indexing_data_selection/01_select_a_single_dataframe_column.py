"""Select a Single DataFrame Column.

Section: 4. Indexing & Data Selection
Question #: 16
Description: Return all values from a specified column.
Difficulty: Easy
Link: https://crackit.ai/problems/select-a-single-dataframe-column/description/
Source: Sheet #23
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use the column name inside square brackets to select a Series.


def select_single_dataframe_column(data, columns, column):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    select_dataframe_column = df[column]
    return select_dataframe_column.to_numpy().tolist()


print(
    select_single_dataframe_column(
        data=[
            [101, 45000, 2],
            [102, 62000, 4],
            [103, 38000, 1],
            [104, 70000, 6],
            [105, 52000, 3],
            [106, 48000, 2],
            [107, 80000, 8],
            [108, 39000, 1],
            [109, 56000, 4],
            [110, 65000, 5],
        ],
        columns=["EmployeeID", "Salary", "Experience"],
        column="Salary",
    )
)
