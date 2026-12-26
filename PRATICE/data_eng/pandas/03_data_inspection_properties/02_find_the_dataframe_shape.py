"""Find the DataFrame Shape.

Section: 3. Data Inspection & Properties
Question #: 12
Description: Return the total number of rows and columns in a DataFrame.
Difficulty: Easy
Link: https://crackit.ai/problems/find-the-dataframe-shape/description/
Source: Sheet #17
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Read the `shape` property, which gives rows followed by columns.


def find_dataframe_shape(data, columns):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    return df.shape


print(
    find_dataframe_shape(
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
    )
)
