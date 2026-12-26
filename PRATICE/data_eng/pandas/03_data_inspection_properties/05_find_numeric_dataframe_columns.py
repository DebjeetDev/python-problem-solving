"""Find Numeric DataFrame Columns.

Section: 3. Data Inspection & Properties
Question #: 15
Description: Identify and return the names of columns containing numeric data.
Difficulty: Medium
Link: https://crackit.ai/problems/find-numeric-dataframe-columns/description/
Source: Sheet #22
"""

import pandas as pd

# Create the DataFrame from the given inputs and apply the specified column types.
# Use `select_dtypes()` to keep only numeric columns.


def find_numeric_dataframe_columns(data, columns, types):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)

    type_maping = dict(zip(columns, types))

    df = df.astype(type_maping)

    numeric_df = df.select_dtypes(include="number")
    return numeric_df.columns.tolist()


print(
    find_numeric_dataframe_columns(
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
        types=["int64", "float64", "string"],
    )
)

print(
    find_numeric_dataframe_columns(
        data=[[301, 85, 92]],
        columns=["StudentID", "Marks", "Attendance"],
        types=["string", "string", "string"],
    )
)
