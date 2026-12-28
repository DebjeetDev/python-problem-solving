"""Select a Row by Position.

Section: 4. Indexing & Data Selection
Question #: 17
Description: Retrieve a row using its numerical position with iloc.
Difficulty: Easy
Link: https://crackit.ai/problems/select-a-row-by-position/description/
Source: Sheet #25
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Use `iloc` with the zero-based row position.


def select_row_by_position(data, columns, position):
    # Write your code here
    df = pd.DataFrame(data, columns=columns)
    result_row = df.iloc[position].tolist()
    return result_row


print(
    select_row_by_position(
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
        position=1,
    )
)
