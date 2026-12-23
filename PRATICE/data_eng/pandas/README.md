# Pandas Practice — Curated Question Bank

**Source:** [Pandas question sheet](https://docs.google.com/spreadsheets/d/1BbYdPn3ijWyLpSy5BELa0ICyNef3WU3wTfNYX-h32m8/edit?gid=0#gid=0)  
**Curated practice set:** 100 questions — 5 per section across 20 subtopics  
**Selection:** Questions were sorted by section and source order; repetitive and similar questions were removed; four original practice questions were added for variety.  
**Organization:** One folder per subtopic, with curated question lists and numbered Python TODO starter files.

> The source sheet contains 200 questions. This project intentionally includes only the curated practice set. Sheet question #52 (“Calculate Student Percentage”) had no public question link and was not selected.

## Setup

On Arch Linux, use a virtual environment rather than system `pip`. From the **repository root**, with an existing `.venv`:

```bash
.venv/bin/python -m pip install -r PRATICE/data_eng/pandas/requirements.txt
```

If `.venv` does not exist, create it first with `python3 -m venv .venv`.

This project pins **pandas 2.3.3** and **NumPy 2.3.5** for Python 3.14 and CPUs that do not support the X86_V2 baseline required by NumPy 2.4+.

Run a practice file with the same environment:

```bash
.venv/bin/python PRATICE/data_eng/pandas/01_series_creation_operations/01_create_a_pandas_series.py
```

To recreate missing curated folders or starter files without overwriting existing work:

```bash
cd PRATICE/data_eng/pandas
python3 setup_project.py
```

## Folder structure

```text
PRATICE/data_eng/pandas/
├── README.md
├── question_bank.csv
├── requirements.txt
├── setup_project.py
├── .gitignore
├── 01_series_creation_operations/
│   ├── questions.md
│   └── *.py starter files
├── 02_dataframe_creation/
│   ├── questions.md
│   └── *.py starter files
├── 03_data_inspection_properties/
│   ├── questions.md
│   └── *.py starter files
├── 04_indexing_data_selection/
│   ├── questions.md
│   └── *.py starter files
├── 05_filtering_conditional_selection/
│   ├── questions.md
│   └── *.py starter files
├── 06_adding_modifying_columns/
│   ├── questions.md
│   └── *.py starter files
├── 07_removing_renaming_data/
│   ├── questions.md
│   └── *.py starter files
├── 08_sorting_ranking/
│   ├── questions.md
│   └── *.py starter files
├── 09_missing_values/
│   ├── questions.md
│   └── *.py starter files
├── 10_duplicate_values/
│   ├── questions.md
│   └── *.py starter files
├── 11_data_type_conversion/
│   ├── questions.md
│   └── *.py starter files
├── 12_string_text_operations/
│   ├── questions.md
│   └── *.py starter files
├── 13_statistical_operations/
│   ├── questions.md
│   └── *.py starter files
├── 14_groupby_aggregation/
│   ├── questions.md
│   └── *.py starter files
├── 15_apply_map_custom_functions/
│   ├── questions.md
│   └── *.py starter files
├── 16_merging_joining_dataframes/
│   ├── questions.md
│   └── *.py starter files
├── 17_concatenating_dataframes/
│   ├── questions.md
│   └── *.py starter files
├── 18_reshaping_pivot_tables/
│   ├── questions.md
│   └── *.py starter files
├── 19_date_time_operations/
│   ├── questions.md
│   └── *.py starter files
└── 20_window_time_based_calculations/
    ├── questions.md
    └── *.py starter files
```

## Curated sections

| Folder | Section | Questions |
|---|---|---:|
| [01_series_creation_operations](01_series_creation_operations/questions.md) | 1. Series Creation & Operations | 5 |
| [02_dataframe_creation](02_dataframe_creation/questions.md) | 2. DataFrame Creation | 5 |
| [03_data_inspection_properties](03_data_inspection_properties/questions.md) | 3. Data Inspection & Properties | 5 |
| [04_indexing_data_selection](04_indexing_data_selection/questions.md) | 4. Indexing & Data Selection | 5 |
| [05_filtering_conditional_selection](05_filtering_conditional_selection/questions.md) | 5. Filtering & Conditional Selection | 5 |
| [06_adding_modifying_columns](06_adding_modifying_columns/questions.md) | 6. Adding & Modifying Columns | 5 |
| [07_removing_renaming_data](07_removing_renaming_data/questions.md) | 7. Removing & Renaming Data | 5 |
| [08_sorting_ranking](08_sorting_ranking/questions.md) | 8. Sorting & Ranking | 5 |
| [09_missing_values](09_missing_values/questions.md) | 9. Missing Values | 5 |
| [10_duplicate_values](10_duplicate_values/questions.md) | 10. Duplicate Values | 5 |
| [11_data_type_conversion](11_data_type_conversion/questions.md) | 11. Data Type Conversion | 5 |
| [12_string_text_operations](12_string_text_operations/questions.md) | 12. String & Text Operations | 5 |
| [13_statistical_operations](13_statistical_operations/questions.md) | 13. Statistical Operations | 5 |
| [14_groupby_aggregation](14_groupby_aggregation/questions.md) | 14. GroupBy & Aggregation | 5 |
| [15_apply_map_custom_functions](15_apply_map_custom_functions/questions.md) | 15. Apply, Map & Custom Functions | 5 |
| [16_merging_joining_dataframes](16_merging_joining_dataframes/questions.md) | 16. Merging & Joining DataFrames | 5 |
| [17_concatenating_dataframes](17_concatenating_dataframes/questions.md) | 17. Concatenating DataFrames | 5 |
| [18_reshaping_pivot_tables](18_reshaping_pivot_tables/questions.md) | 18. Reshaping & Pivot Tables | 5 |
| [19_date_time_operations](19_date_time_operations/questions.md) | 19. Date & Time Operations | 5 |
| [20_window_time_based_calculations](20_window_time_based_calculations/questions.md) | 20. Window & Time-Based Calculations | 5 |

## Workflow

1. Open a section folder and read its curated `questions.md` file.
2. Open a numbered `.py` starter file and replace its `# TODO` comments with your solution.
3. Run and test the file with Python, pandas, and NumPy using your virtual environment.
4. Use `question_bank.csv` as the curated practice index. The `Source` column identifies sheet questions and original additions.

## Original additions

- Section 9: Interpolate Missing Numeric Values
- Section 13: Calculate Coefficient of Variation
- Section 18: Unstack a MultiIndex DataFrame
- Section 20: Calculate Cumulative Product of Daily Sales
