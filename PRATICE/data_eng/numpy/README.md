# NumPy Practice — Curated Question Bank

**Source:** [NumPy question sheet](https://docs.google.com/spreadsheets/d/1xOTKXfa-MJ2z3Ei14H9mAt4Wtgzfp8xiP9M4gCIG4zA/edit?usp=sharing)  
**Curated practice set:** 80 questions — 5 per section  
**Selection:** Repetitive and similar questions were removed; four original practice questions were added for variety.  
**Organization:** One folder per section, with curated question lists and numbered Python starter files.

> The source sheet contains 135 accessible questions. This project intentionally includes only the curated practice set. The sheet header also mentions 15 pilot questions that were not visible in the accessible tab.

## Setup

On Arch Linux, use a virtual environment rather than system `pip`. From the **repository root**, with an existing `.venv`:

```bash
.venv/bin/python -m pip install -r PRATICE/numpy/requirements.txt
```

If `.venv` does not exist, create it first with `python3 -m venv .venv`.

Run a practice file with the same environment:

```bash
.venv/bin/python PRATICE/numpy/01_array_creation/01_create_an_array_of_ones.py
```

To recreate missing curated folders or starter files without overwriting existing work:

```bash
cd PRATICE/numpy
python3 setup_project.py
```

## Folder structure

```text
PRATICE/
└── numpy/
    ├── README.md
    ├── question_bank.csv
    ├── requirements.txt
    ├── setup_project.py
    ├── .gitignore
    ├── 01_array_creation/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 02_array_properties_data_types/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 03_array_indexing_slicing/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 04_array_arithmetic_mathematical_operations/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 05_reshaping_dimension_manipulation/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 06_statistical_operations/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 07_boolean_indexing_filtering/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 08_joining_splitting_arrays/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 09_sorting_searching_unique_elements/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 10_axis_based_operations/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 11_broadcasting_vectorization/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 12_copy_view_memory/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 13_random_number_generation/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 14_linear_algebra_matrix_operations/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 15_missing_values_data_cleaning/
    │   ├── questions.md
    │   └── *.py starter files
    ├── 16_real_world_data_analytics_machine_learning/
    │   ├── questions.md
    │   └── *.py starter files
```

## Curated sections

| Folder | Section | Questions |
|---|---|---:|
| [01_array_creation](01_array_creation/questions.md) | 1. Array Creation | 5 |
| [02_array_properties_data_types](02_array_properties_data_types/questions.md) | 2. Array Properties & Data Types | 5 |
| [03_array_indexing_slicing](03_array_indexing_slicing/questions.md) | 3. Array Indexing & Slicing | 5 |
| [04_array_arithmetic_mathematical_operations](04_array_arithmetic_mathematical_operations/questions.md) | 4. Array Arithmetic & Mathematical Operations | 5 |
| [05_reshaping_dimension_manipulation](05_reshaping_dimension_manipulation/questions.md) | 5. Reshaping & Dimension Manipulation | 5 |
| [06_statistical_operations](06_statistical_operations/questions.md) | 6. Statistical Operations | 5 |
| [07_boolean_indexing_filtering](07_boolean_indexing_filtering/questions.md) | 7. Boolean Indexing & Filtering | 5 |
| [08_joining_splitting_arrays](08_joining_splitting_arrays/questions.md) | 8. Joining & Splitting Arrays | 5 |
| [09_sorting_searching_unique_elements](09_sorting_searching_unique_elements/questions.md) | 9. Sorting, Searching & Unique Elements | 5 |
| [10_axis_based_operations](10_axis_based_operations/questions.md) | 10. Axis-Based Operations | 5 |
| [11_broadcasting_vectorization](11_broadcasting_vectorization/questions.md) | 11. Broadcasting & Vectorization | 5 |
| [12_copy_view_memory](12_copy_view_memory/questions.md) | 12. Copy, View & Memory | 5 |
| [13_random_number_generation](13_random_number_generation/questions.md) | 13. Random Number Generation | 5 |
| [14_linear_algebra_matrix_operations](14_linear_algebra_matrix_operations/questions.md) | 14. Linear Algebra & Matrix Operations | 5 |
| [15_missing_values_data_cleaning](15_missing_values_data_cleaning/questions.md) | 15. Missing Values & Data Cleaning | 5 |
| [16_real_world_data_analytics_machine_learning](16_real_world_data_analytics_machine_learning/questions.md) | 16. Real-World Data Analytics & Machine Learning | 5 |

## Workflow

1. Open a section folder and read its curated `questions.md` file.
2. Open a numbered `.py` starter file and replace its `# TODO` comments with your solution.
3. Run and test the file with Python and NumPy using your virtual environment.
4. Use `question_bank.csv` as the curated practice index. The `Source` column identifies sheet questions and original additions.

## Original additions

- Section 1: Create a 2D Array of Zeros
- Section 10: Calculate Row-Wise Range
- Section 12: Check Whether Arrays Share Memory
- Section 13: Generate Random Integers in a Range
