# Class Grade Calculator

> A command-line program that records students' grades and reports who passed, who needs a make-up exam and who failed.

| Status | Python | Started | Last updated |
|---|---|---|---|
| 🟢 QA testing and bug Fixing | 3.13 | 2026-11-25 | 2026-12-14 |

---

## 💡 The Idea

**Problem:** A teacher wants to record the grades of the students in a class and see, from the terminal, who passed, who needs a make-up exam and who failed.

---

### Expected output


#### Selection screen
```text
Students 1/1

1 - Bruno
2 - Carla
3 - Marcelo

Type student or command (Type -h for manual): _
```

#### Help screen
```text
Student: -h
- Type a student by name to select
- Type ">" to next page 
- Type "<" to previous page 
- Type "+" to create a student
- Type "!" to delete a student
- Type "?" to summarize grades
- Type "-h" for help manual
- Type "-x" to exit

Type "exit" to leave manual: 
```

#### Creation
```text
Create student: ANA
Do you want to create student "ANA"? (Y/n)

✔ Student "ANA" added.
Type student or command (Type -h for manual): _
```

#### Deletion
```text
Delete student: ANA
Do you want to delete student "ANA"? (Y/n)

✔ Student "ANA" deleted.
Type student or command (Type -h for manual): _
```

#### Select student
```text
Type student or command (Type -h for manual): ANA

Student: ANA
Math: 0.0
English: 0.0

Average: 0.0

Do you want to change ANA's grade (Y/n)? _
```

#### Change student grade
```text
Do you want to change ANA's grade (Y/n)? Y

Math: 0.0 <-
English: 0.0
[ Leave ]

✘ Invalid grade: must be between 0 and 10.

New grade: _
Math: 10.0

Math: 10.0 
English: 0.0
[ Leave ] <-
```

#### Summary
```text
--- Class report ---

1. ANA     | Average: 8.17 | Passed
2. BRUNO   | Average: 6.00 | Make-up exam
3. CARLA   | Average: 4.50 | Failed

Class average: 6.22
```

---

### Features

- [X] student selection screen (max 10 students)
- [X] help screen 
- [X] student creation
- [X] student deletion
- [X] student selection
- [X] student's grade change
- [X] students summary
- [X] **Extra — Persistence:** save and load the class from a JSON file, so data survives between runs.

## 🚀 Getting Started

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install questionary

# 3. Run
python main.py
```

> Students are saved in `students.json`. The file is created on the first save.

---

## 📁 Project Structure

```text
1-calc-grades-average/
├── main.py            # screens, commands and main loop
├── students.py        # Student class, Subject enum and summary
├── file.py            # load and save students (JSON)
├── colors.py          # terminal color codes
├── students.json      # saved data (ignored by Git)
├── .gitignore
└── README.md
```

---

## 🔍 Observations

- average ≥ 7.0 → `"Passed"`
- 5.0 ≤ average < 7.0 → `"Make-up exam"`
- average < 5.0 → `"Failed"`


## 📝 Logs

<!-- Dev log: dated entries on lessons learned, problems and discoveries. Newest first. -->

### 2026-11-25
- Project created.

### 2026-11-26
- Requirements defined.

### 2026-11-27
- Initial attempts to student's screen.

### 2026-11-28
- Help screen done and exit program command.

### 2026-11-29
- Previous and foward command.

### 2026-12-07
- Summary screen, depracated OS usage and student overhall.

### 2026-12-08
- Deletion screen, creation screen and student listing index and lower() bug.

### 2026-12-09
- Change grade screen and color scheme

### 2026-12-10
- ENTER key logic for standard answer

### 2026-12-14
- JSON save and load, gitignore and no students registered message (QA Start)

---

## 🔗 References (if new knowledge)
[Clear the terminal in python](https://stackoverflow.com/questions/2084508/clear-the-terminal-in-python)

[How do i pad a string with zeros?](https://stackoverflow.com/questions/339007/how-do-i-pad-a-string-with-zeros)

[Check if item is in an array list](https://stackoverflow.com/questions/11251709/check-if-item-is-in-an-array-list)

[Switch Case](https://www.geeksforgeeks.org/python/switch-case-in-python-replacement/)

[Classes](https://www.w3schools.com/python/python_classes.asp)

[How to round up a number](https://stackoverflow.com/questions/2356501/how-do-you-round-up-a-number)

[Modules](https://www.w3schools.com/python/python_modules.asp)

[Longest string in list](https://www.geeksforgeeks.org/python/python-longest-string-in-list/)

[Repeat String](https://stackoverflow.com/questions/3391076/repeat-string-to-a-certain-length)

[How do python functions handle the types of parameters that you pass in](https://stackoverflow.com/questions/2489669/how-do-python-functions-handle-the-types-of-parameters-that-you-pass-in)

[Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

[@property](https://pythonacademy.com.br/blog/como-utilizar-property-no-python)

[sum()](https://www.w3schools.com/python/ref_func_sum.asp)

[Generator expression](https://docs.python.org/3/tutorial/classes.html#generator-expressions)

[Replacing OS system (os.system depracated)](https://docs.python.org/3/library/subprocess.html#replacing-os-system)

[Enumerate()](https://docs.python.org/3/builtins/functions.html#enumerate)

[Padding 00](https://docs.python.org/3/library/string.html#format-specification-mini-language)

[ENUM Value](https://docs.python.org/3/library/enum.html#enum.Enum.value)

[String concatenation with (f"")](https://4geeks.com/en/how-to/how-to-concatenate-strings-on-python)

[next](https://docs.python.org/3/builtins/functions.html#next)

[Sorting](https://docs.python.org/3/howto/sorting.html)

[Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)

[questionary: select](https://questionary.readthedocs.io/en/stable/pages/types.html#select)

[Colors](https://stackoverflow.com/questions/287871/how-do-i-print-colored-text-to-the-terminal)

[with](https://www.geeksforgeeks.org/python/with-statement-in-python/)

[JSON in python](https://docs.python.org/3/library/json.html)

---

## 🔙 Navigation

[⬅️ Back to hub](../README.md)