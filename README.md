# Student Grade Tracker

A command-line Python program that helps a teacher keep track of students and their test scores. It works out averages and letter grades automatically and saves everything to a file, so the data is still there next time.

## Why I built it
Teachers often keep grades on paper or spread across different places. Working out each student's average and letter grade by hand takes time and invites mistakes. This program does that work for them.

## Features
- Add and remove students
- Add test scores (0–100), with checks that reject letters and out-of-range numbers
- Report with each student's average and letter grade (A–F)
- Class statistics: the top student, the class average, and which letter grades appear
- Saves to and loads from `grades.txt` automatically

## How to run it
You need Python 3. No extra packages are required.

```
python grade_tracker.py
```

Then choose from the menu:

```
1. Add a student
2. Add a score
3. Show report
4. Show class stats
5. Remove a student
6. Save and quit
```

## How it works
- Students are stored in a **dictionary** that maps each name to a **list** of scores.
- Each feature is its own **function**, and `main()` runs the menu loop.
- `try` / `except` handles bad input (`ValueError`) and file problems (`FileNotFoundError`, `IOError`), so the program doesn't crash.
- Names are cleaned with `.strip().title()`, so "maya" and "Maya " count as the same student.

## Bugs I fixed along the way
- **Divide by zero:** a student with no scores crashed the average. Now their average is 0.
- **Duplicate students:** the same name typed with different capital letters created two students. Names are now normalized before saving.

## What I'd add next
- A web version with a simple UI (Flask or FastAPI)
- Export the report to CSV
- Weighted grades, for example homework vs. tests
