"""Select a Specific DataFrame Cell.

Section: 4. Indexing & Data Selection
Question #: 18
Description: Retrieve a single value using a given row label and column name with at.
Difficulty: Easy
Link: https://crackit.ai/problems/select-a-specific-dataframe-cell/description/
Source: Sheet #29
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use `at` with the row label followed by the column name.


def select_specific_dataframe_cell(data, columns, labels, row_label, column):
    # Write your code here
    df = pd.DataFrame(data, columns=columns, index=labels)
    labels_with_col_name = int(df.at[row_label, column])
    return labels_with_col_name


print(
    select_specific_dataframe_cell(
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
        labels=[
            "E105",
            "E101",
            "E108",
            "E103",
            "E110",
            "E102",
            "E109",
            "E104",
            "E107",
            "E106",
        ],
        row_label="E101",
        column="Salary",
    )
)
