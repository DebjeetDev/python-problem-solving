"""Convert a Series Into a DataFrame.

Section: 2. DataFrame Creation
Question #: 10
Description: Convert a Pandas Series into a DataFrame with a specified column name.
Difficulty: Easy
Link: https://crackit.ai/problems/convert-a-series-into-a-dataframe/description/
Source: Sheet #12
"""

import pandas as pd

# Create a Series from the numbers.
# Convert the Series into a named DataFrame column and return the rows.


def convert_series_to_dataframe(nums, column):
    # Write your code here
    s = pd.Series(nums)
    df = s.to_frame(name=column)
    return df.to_numpy().tolist()


print(
    convert_series_to_dataframe(
        nums=[12, 7, 25, 0, 19, 4, 33, 8, 12, 5], column="Points"
    )
)
