# 🔢 Pattern Generator and Number Analyzer

A simple Python console program that generates numeric triangle patterns and analyzes a range of numbers for even/multiple-of-three sums.

---

## 📌 Objective

To build a menu-driven Python program that:
- Displays a **numeric pattern** (triangle-style) based on a user-given number of rows.
- **Analyzes a range of numbers** entered by the user — summing even numbers and listing multiples of 3.

This project is meant as practice for **loops, nested loops, conditionals, and basic user input handling** in Python.

---

## 📝 Problem Statement

Write a Python program that:
1. Shows a menu with 4 pattern/analysis options:
   - Right-angled Triangle
   - Pyramid
   - Left-angle Triangle
   - Analyze a Range of Numbers
2. Takes the user's menu choice as input.
3. Asks the user for the number of rows and prints a **numeric pattern** where numbers increase continuously across rows (not resetting each row).
4. Asks the user for a **start and end range**, then:
   - Prints all **even numbers** in that range and their sum.
   - Prints all **multiples of 3** in that range and their sum.

---

## ⚙️ Program Flow

<details>
<summary><strong>Click to expand the step-by-step flow</strong></summary>

```
START
  │
  ▼
Print welcome message
  │
  ▼
Display menu (1-4 pattern options)
  │
  ▼
Take user's menu choice (input is only printed, not used to branch)
  │
  ▼
Ask for number of rows → store in variable `a`
  │
  ▼
┌───────────────────────────────────────────┐
│ Loop i = 0 to a-1                          │
│   Loop j = 1 to i+1                        │
│     print current value of `a`, then a += 1│
│   move to next line                        │
└───────────────────────────────────────────┘
  │
  ▼
Print separator line
  │
  ▼
Display menu again (1-4 options)
  │
  ▼
Take user's menu choice (again, not used to branch)
  │
  ▼
Ask for start & end of number range
  │
  ▼
┌───────────────────────────────────────────┐
│ Loop i = start to end                      │
│   If i is even → add to sum `s`, print it  │
└───────────────────────────────────────────┘
  │
  ▼
Print sum of even numbers
  │
  ▼
┌───────────────────────────────────────────┐
│ Loop i = start to end                      │
│   If i is a multiple of 3 → print it       │
└───────────────────────────────────────────┘
  │
  ▼
Print sum message (multiples of 3)
  │
  ▼
END
```

</details>

---

## 🧩 Menu Options (as displayed)

| Option | Description |
|--------|-------------|
| 1 | Right-angled Triangle |
| 2 | Pyramid |
| 3 | Left-angle Triangle |
| 4 | Analyze a Range of Numbers |

> ⚠️ **Note:** The menu choice is currently only *displayed* (`print(input(...))`) — it does not actually branch the program into different logic. The pattern block and range-analysis block always run regardless of the option picked. See [Known Issues](#-known-issues--suggestions) below.

---

## ▶️ How to Run

```bash
python pr2.py
```

You will be prompted for:
1. A menu choice (1–4) — currently cosmetic.
2. Number of rows for the pattern.
3. Start and end of a number range.

---

## 🖥️ Sample Run (Screenshots)

<details>
<summary><strong>📷 Click to view code screenshots</strong></summary>

### Screenshot 1
![Code Screenshot 1](images/code_screenshot_1.png)

### Screenshot 2
![Code Screenshot 2](images/code_screenshot_2.png)

</details>

---

## 🐞 Known Issues / Suggestions

<details>
<summary><strong>Click to expand</strong></summary>

- The menu `input()` is printed but never stored/compared, so all four options run the same code — an `if/elif` block based on the choice would make the menu actually functional.
- Minor typos in menu text: `"right-aangled"`, `"chpice"`, `"choie"`.
- The **odd-sum line** at the end (`print(f"sum is: {s} odd")`) reuses the variable `s` from the even-number loop, so it currently prints the **even sum again** mislabeled as "odd" — a separate accumulator is needed for the multiples-of-3 sum.
- The last loop is labeled "odd" in the output message but actually checks **multiples of 3**, not odd numbers — the label should be corrected for clarity.
- Variable `a` is reused as both the row-count and the running pattern number, which works but can be confusing — a separate counter variable would improve readability.

</details>

---

## 👤 Author

*(Add your name here)*

---

## 📂 Files Included

- `pr2.py` — main Python source file
- `images/` — code screenshots referenced in this README
