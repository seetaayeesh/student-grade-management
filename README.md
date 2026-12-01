# Student Grade Management

[راهنمای فارسی](README_FA.md)

A terminal exercise for entering students and course grades, calculating weighted GPAs, and exploring the results.

## Quick install on Ubuntu

Run this command in a terminal with `curl` and Python 3.8 or newer.

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/seetaayeesh/student-grade-management/main/install.sh | bash'
```

Start the program with `~/.local/bin/student-grade-management`. Run the same install command to update. If needed, install the prerequisites with `sudo apt update && sudo apt install curl python3`.

To run from a local copy, use `python3 main.py` on Linux or macOS and `py main.py` on Windows. The program uses only the Python standard library.

## Use the menu

| Option | What it does |
| --- | --- |
| `1` | Add a student and at least one course |
| `2` | View all students, courses, and GPAs |
| `3` | Rank students by GPA |
| `4` / `5` | Show all students tied for the highest or lowest GPA |
| `6` | List students with a GPA below 12 |
| `7` | Search by last name, ignoring letter case |
| `8` | Exit |

Use whole numbers of at least 1 for course units and grades from 0 to 20. Use a dot for decimals. The program keeps records for the current session.

## Example

Add a student with Math (3 units, grade 18) and Art (1 unit, grade 10). Option `2` displays the following report.

```text
Ali Ahmadi — GPA: 16.00
  Math: 18 (3 units)
  Art: 10 (1 unit)
```

The program multiplies each grade by its course units, adds the results, and divides by total units. Here that is `(3 × 18 + 1 × 10) ÷ 4 = 16`.

[MIT license](LICENSE)
