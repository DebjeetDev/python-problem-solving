"""Select Every Alternate Record.

Section: 4. Indexing & Data Selection
Question #: 20
Description: Return every second row from a DataFrame, starting with the first row.
Difficulty: Easy
Link: https://crackit.ai/problems/select-every-alternate-record/description/
Source: Sheet #32
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use an `iloc` slice with a step of two.


def select_alternate_records(data, columns):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    df_given_input = df.iloc[::2]
    return df_given_input.values.tolist()


print(
    select_alternate_records(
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
