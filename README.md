# Interactive Personal Data Collector

A simple Python script that collects a user's personal details through the
console, displays the collected data along with its type and memory
identity (`id()`), and calculates the user's birth year.

---

## 🎯 Objective

The goal of this program is to demonstrate fundamental Python concepts —
**input handling, type casting, variables, and the `id()`/`type()`
built-in functions** — by building a small interactive script that:

- Collects personal information from the user (name, age, height, favourite number)
- Displays each value along with its **data type** and **memory address**
- Calculates the user's **birth year** from their age
- Prints a friendly welcome and goodbye message

---

## 🔄 Program Flow

```
1. Print a welcome message
2. Prompt the user to enter:
      - Name              (string)
      - Age               (integer)
      - Height in meters  (float)
      - Favourite number  (integer)
3. Print a "data collected" confirmation message
4. For each collected value, print:
      - The value itself
      - Its data type      -> type()
      - Its memory address -> id()
5. Calculate birth_year = 2026 - age
6. Print the birth year
7. Print a goodbye message
```

**Flow diagram:**

```
Start
  │
  ▼
Welcome Message
  │
  ▼
Collect Inputs (name, age, height, favourite_number)
  │
  ▼
Display Collected Data (value, type, id) for each field
  │
  ▼
Calculate Birth Year (2026 - age)
  │
  ▼
Display Birth Year
  │
  ▼
Goodbye Message
  │
  ▼
End
```

---

## ❓ Problem Statement

Write a Python program that:

1. Greets the user with a welcome message.
2. Interactively collects the following details from the user:
   - Name
   - Age
   - Height (in meters)
   - Favourite number
3. Converts the inputs to their appropriate data types (`int`, `float`, `str`).
4. Displays each collected value, along with its **type** and **unique
   memory identifier**, to help the user understand how Python stores
   different data types in memory.
5. Uses the collected age to calculate and display the user's **birth year**.
6. Ends the program with a thank-you/goodbye message.

---

## 🧩 Key Concepts Demonstrated

| Concept          | Where it's used                                   |
|-------------------|----------------------------------------------------|
| `input()`         | Collecting name, age, height, favourite number     |
| Type casting       | `int()`, `float()` conversions on raw input        |
| `type()`           | Displaying the data type of each variable          |
| `id()`             | Displaying the memory identity of each variable     |
| Arithmetic operation | `birth_year = 2026 - age`                        |
| String formatting / `print()` | Structuring readable console output      |

---

## ▶️ How to Run

```bash
python3 pr1.py
```

You will be prompted to enter your **name**, **age**, **height (in meters)**,
and **favourite number**, one at a time.

---

## 📤 Sample Output

Below is a sample run of the program (see also [`output.txt`](./output.txt)):

```
Welcome to the interactive personal data collector!

please enter your name:Alex
please enter your age:25
please enter your hight in meters:1.75
please enter your favourite numbers:7

Thank You! Here is the information we collected:

Alex
<class 'str'>
140364521977392

25
<class 'int'>
11756456

1.75
<class 'float'>
140364523254352

7
<class 'int'>
11755880

2001
Thank you for using the Personal data collector . Goodbye!
```

> **Note:** The numeric values shown by `id()` (memory addresses) will differ
> on every run and every machine — this is expected behavior in Python.

---

## 👤 Author

**Author:** *[Your Name Here]*
**File:** `pr1.py`
**Language:** Python 3

---

## 📌 Possible Improvements

- Add input validation (e.g., handle non-numeric input for age/height gracefully using `try/except`).
- Fix minor spelling issues (`hight` → `height`, `favourite_number` for a single number is fine, but the prompt says "numbers" — could be clarified to singular).
- Use f-strings for cleaner, more readable output formatting.
