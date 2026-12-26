"""Create a Student DataFrame.

Section: 2. DataFrame Creation
Question #: 6
Description: Create a DataFrame using given student names, ages and marks. Return the table rows.
Difficulty: Easy
Link: https://crackit.ai/problems/create-a-student-dataframe/description/
Source: Sheet #7
"""

import pandas as pd

# Create a DataFrame with Name, Age and Marks columns.
# Return the rows as a nested Python list.


def create_student_dataframe(names, ages, marks):
    # Write your code here
    df = pd.DataFrame({"Name": names, "Age": ages, "Marks": marks})
    return df.to_numpy().tolist()


print(
    create_student_dataframe(
        names=[
            "Asha",
            "Ravi",
            "Meera",
            "Karan",
            "Neha",
            "Amit",
            "Diya",
            "Arjun",
            "Riya",
            "Vijay",
        ],
        ages=[18, 19, 18, 20, 19, 18, 21, 20, 19, 18],
        marks=[75, 82, 91, 64, 88, 59, 95, 70, 80, 66],
    )
)
