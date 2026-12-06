# Python Problem-Solving Journey

Building the ability to understand problems, develop logic, write Python, and test solutions independently—one exercise at a time.

## About This Repository

This repository documents my hands-on Python practice and, gradually, my study of Data Structures and Algorithms (DSA).

My starting point is basic Python syntax. My current focus is turning a problem statement into clear steps and working code, beginning with lists and then dictionaries. The goal is understanding, not memorizing solutions or collecting solved-problem counts.

## Learning Goals

- Identify a problem’s inputs, outputs, and rules.
- Break a problem into smaller steps before coding.
- Build solutions using Python fundamentals.
- Trace execution and debug incorrect assumptions.
- Test normal inputs and edge cases.
- Explain why a solution works.
- Learn DSA progressively as the necessary foundations develop.

## Repository Structure

```text
DAILY_PRATICE/
├── README.md                   # Repository overview
├── .gitignore                  # Files excluded from version control
├── main.py                     # Existing scratch file; not an exercise runner
├── DSA/                        # Reserved for future DSA study
└── PRATICE/
    └── LIST/
        └── DAY-01/
            ├── README.md       # Daily learning notes
            └── 01-total-price.py
```

The folder name `PRATICE` reflects the current project structure. More topic folders, day folders, and exercise files will be added as I practise.

## How Practice Is Organized

- **One topic folder** groups related exercises, such as `LIST`.
- **One day folder** contains the exercises attempted during that practice day.
- **One Python file per problem** keeps implementations separate and easy to revisit.
- **One daily README** records learning, mistakes, and open questions.
- Exercise numbering starts at `01` within each new day.
- Each exercise runs independently; `main.py` is not required to run them.

Example exercise filename:

```text
01-total-price.py
```

I can complete one exercise or several in a day. The priority is understanding the work, not reaching a daily quota.

## Running an Exercise

Use Python 3.9 or newer for the current examples, which may use annotations such as `list[int]`.

From the repository root:

```bash
python PRATICE/LIST/DAY-01/01-total-price.py
```

If your system uses `python3`:

```bash
python3 PRATICE/LIST/DAY-01/01-total-price.py
```

The current exercise uses only the Python standard library. No additional packages are required.

## My Problem-Solving Workflow

1. **Understand:** Identify the input, expected output, and important conditions.
2. **Work manually:** Solve a small example without code.
3. **Plan:** Describe the steps in plain English.
4. **Implement:** Translate those steps into Python.
5. **Test:** Check normal cases and relevant edge cases.
6. **Review:** Explain the result and investigate mistakes.
7. **Reflect:** Record what I learned and what needs more practice.

## Current Learning Record

| Area | Status | Evidence / Next Step |
|---|---|---|
| Problem understanding | Learning | Practising identifying inputs, outputs, and rules |
| Lists and iteration | Practising | Implemented a running-total exercise |
| Function parameters | Practising | Corrected a loop to use its parameter instead of an outside variable |
| Edge-case reasoning | Learning | Explain why an empty list returns zero |
| Dictionaries | Not started | Planned after initial list practice |
| Formal DSA study | Not started | Build problem-solving foundations first |

Statuses reflect current evidence, not mastery. Topics will be revisited through unfamiliar exercises.

## Practice Log

| Topic | Day | Exercise | Focus |
|---|---|---|---|
| Lists | [Day 01](PRATICE/LIST/DAY-01/README.md) | [Total Price](PRATICE/LIST/DAY-01/01-total-price.py) | Loops, running totals, parameters, and return values |

## What I Record in Daily Notes

- Problems attempted.
- My approach and reasoning.
- Mistakes and how I corrected them.
- Test cases and expected results.
- Concepts that need revision.
- The next small learning objective.

## Practice Principles

- Try reasoning before asking for a solution.
- Use hints when stuck, then attempt the next step independently.
- Keep code readable rather than unnecessarily clever.
- Distinguish working code from efficient code.
- Keep meaningful learning notes—not just finished answers.
- Mark a concept mastered only after explaining it and applying it independently.

---

**The goal: learn to think, reason, debug, and solve—not just write code that runs.**
