"""Select a Portion of a DataFrame.

Section: 4. Indexing & Data Selection
Question #: 19
Description: Extract a rectangular portion using given row and column position ranges.
Difficulty: Medium
Link: https://crackit.ai/problems/select-a-portion-of-a-dataframe/description/
Source: Sheet #31
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use two slices inside `iloc`: one for rows and one for columns.


def select_dataframe_portion(data, columns, row_start, row_stop, col_start, col_stop):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    ans = df.iloc[row_start:row_stop, col_start:col_stop]
    return ans.values.tolist()


print(
    select_dataframe_portion(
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
        row_start=1,
        row_stop=4,
        col_start=1,
        col_stop=3,
    )
)

print(
    select_dataframe_portion(
        data=[[201, 8, 150], [202, 0, 90], [203, 12, 200], [204, 5, 120]],
        columns=["ProductID", "Stock", "Price"],
        row_start=0,
        row_stop=2,
        col_start=0,
        col_stop=2,
    )
)
