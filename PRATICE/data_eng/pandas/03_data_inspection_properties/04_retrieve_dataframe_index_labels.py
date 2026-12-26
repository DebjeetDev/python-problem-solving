"""Retrieve DataFrame Index Labels.

Section: 3. Data Inspection & Properties
Question #: 14
Description: Return all index labels from a given DataFrame.
Difficulty: Easy
Link: https://crackit.ai/problems/retrieve-dataframe-index-labels/description/
Source: Sheet #21
"""

import pandas as pd

# Create the DataFrame from the given inputs.
# Read its `index` property.


def retrieve_dataframe_index_labels(data, columns, labels):
    # Write your code here
    df = pd.DataFrame(data, columns=columns, index=labels)
    return df.index.astype(str).tolist()


print(
    retrieve_dataframe_index_labels(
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
    )
)
