"""Display the First N Records.

Section: 3. Data Inspection & Properties
Question #: 11
Description: Return the first N rows of a DataFrame using head().
Difficulty: Easy
Link: https://crackit.ai/problems/display-the-first-n-records/description/
Source: Sheet #15
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use `head(n)` to select the required rows.


def display_first_n_records(data, columns, n):
    # Write your code here
    if n == 0:
        return []
    df = pd.DataFrame(data, columns=columns)
    return df.head(n).values.tolist()


print(
    display_first_n_records(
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
        n=3,
    )
)
