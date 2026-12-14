# Python-100-Days

A personal learning log and code repository for learning Python from the basics to advanced concepts.

---

## Progress & Topics Covered

So far, **17 lessons** have been completed, covering Python fundamentals, control flow, built-in utilities, modules, strings, lists, and tuples.

| # | File | Topic | Key Concepts Learned |
| :-: | :--- | :--- | :--- |
| 01 | [`01_Basics.py`](./01_Basics.py) | **Python Basics & Output** | Printing strings, integers, and booleans with `print()`; customizing output using `sep` and `end` parameters |
| 02 | [`02_DataTypes.py`](./02_DataTypes.py) | **Data Types** | Numeric, boolean, and sequence/collection types (`int`, `float`, `complex`, `bool`, `str`, `list`, `tuple`, `set`, `dict`); creating strings, tuples, sets, and dictionaries using literals and constructors (`tuple()`, `set()`, `dict()`) |
| 03 | [`03_variables.py`](./03_variables.py) | **Variables** | Dynamic typing and dynamic binding (reassigning variable types); single-line multiple statements, tuple unpacking (`a, b, c = 4, 5, 6`), and chained assignment (`a = b = c = 100`) |
| 04 | [`04_user_input_and_type_conversion.py`](./04_user_input_and_type_conversion.py) | **User Input & Type Conversion** | Reading console input with `input()`; explicit type conversion (`int()`, `str()`, `float()`, `bool()`, `complex()`, `list()`) |
| 05 | [`05_Operators.py`](./05_Operators.py) | **Operators** | Categories of Python operators; practical examples of Logical (`and`, `or`, `not`), Bitwise (`&`, `\|`, `>>`, `<<`, `~`), Identity (`is` with integers, strings, lists), and Membership (`in`, `not in`) operators |
| 06 | [`06_Decision-Control.py`](./06_Decision-Control.py) | **Decision Control** | Conditional branching with `if`, `elif`, `else`, and nested `if` statements (email & password validation flow) |
| 07 | [`07_Loops.py`](./07_Loops.py) | **Loops (`while`)** | Overview of `for` and `while` loops; generating a multiplication table using a `while` loop |
| 08 | [`08_game.py`](./08_game.py) | **Guessing Game, `range()`, & `for` Loops** | Number guessing game setup with `random.randint()`; `range(start, stop, step)` (including negative steps); iterating with `for` over `range`, strings, lists, tuples, and sets |
| 09 | [`09_Nested.py`](./09_Nested.py) | **Nested Loops** | Using nested `for` loops to print a right-angled star (`*`) pattern based on user input |
| 10 | [`10_break-continue-pass.py`](./10_break-continue-pass.py) | **Loop Control Statements** | Controlling loop execution using `continue`, `break`, and `pass` |
| 11 | [`11_Buit-in-function.py`](./11_Buit-in-function.py) | **15 Built-in Functions** | `print()`, `input()`, `type()`, `int()`, `abs()`, `pow()`, `min()` / `max()`, `round()`, `divmod()`, `bin()` / `oct()` / `hex()`, `id()`, `ord()`, `len()`, `sum()`, and `help()` |
| 12 | [`12_modules.py`](./12_modules.py) | **Python Modules** | Using standard library modules: `math` (`pi`, `factorial`, `pow`, `sqrt`), `random` (`randint`, `shuffle`), `time` (`time`, `ctime`, `sleep`), and `os` (`getcwd`, `listdir`) |
| 13 | [`13_strings.py`](./13_strings.py) | **Strings Fundamentals** | Strings as Unicode character sequences; single, double, and multi-line (`"""`) quotes; positive & negative indexing; slicing with step & string reversal (`[::-1]`); string immutability and `del` |
| 14 | [`14_stringOperations.py`](./14_stringOperations.py) | **String Operations** | Arithmetic (`+` concatenation, `*` repetition), relational (lexicographical comparison & case order), logical (`and`, `or`, `not` with empty `""` vs non-empty truthiness), looping over strings/slices, and membership (`in`, `not in`) |
| 15 | [`15_stringFunctions.py`](./15_stringFunctions.py) | **String Functions & Methods** | `len()`, `max()`, `min()`, `sorted()` (with `reverse=True`), case methods (`capitalize()`, `title()`, `upper()`, `lower()`, `swapcase()`), `count()`, `find()` vs `index()`, `startswith()` / `endswith()`, `format()`, validation checks (`isalnum()`, `isalpha()`, `isdecimal()`, `isdigit()`, `isidentifier()`), `split()`, `join()`, `replace()`, and `strip()` |
| 16 | [`16_List.py`](./16_List.py) | **Lists** | Lists vs arrays; indexing, editing, adding (`append()`, `insert()`), and deleting (`del`, `remove()`); `len()`, `max()`, `min()`, `sum()`, `sorted()`, `count()`; exercises: word capitalization, extracting email usernames, and removing duplicates |
| 17 | [`17_Tuples.py`](./17_Tuples.py) | **Tuples** | Ordered immutable collections (`()`, `tuple()`); single-element tuple syntax with trailing comma (`("One",)`), nested tuples, indexing, immutability vs lists, concatenation concept, and deleting with `del` |

---

## Summary of Concepts Learned

- **Core Foundations:** `print()` formatting, dynamic typing/binding, user input, and explicit type casting.
- **Operators & Control Flow:** Logical, bitwise, identity, and membership operators; `if`/`elif`/`else`; `while` and `for` loops; `range()`; nested loops; `break`, `continue`, and `pass`.
- **Built-ins & Standard Library:** 15 core built-in functions plus hands-on usage of `math`, `random`, `time`, and `os`.
- **Strings:** Creation, indexing, slicing, immutability, concatenation/repetition, lexicographical comparison, truthiness, iteration, membership checks, and built-in string methods (`split()`, `join()`, `format()`, `find()`/`index()`, `replace()`, `strip()`, validation checks).
- **Lists & Tuples:** Mutable lists vs immutable tuples, indexing, adding/editing/deleting (`append()`, `insert()`, `del`, `remove()`), single-element tuple syntax, and practical exercises (sentence capitalization, email username extraction, duplicate removal).

---

## How to Install Python (Quick Guide)

- **Windows:** Download the installer from [python.org](https://www.python.org/downloads/), run it, and check **"Add python.exe to PATH"** before clicking **Install Now**.
- **macOS:** Download from [python.org](https://www.python.org/downloads/) or run `brew install python` via Homebrew.
- **Linux (Ubuntu/Debian):** Run `sudo apt update && sudo apt install python3`.

Verify your installation in a terminal:

```bash
python --version
```
*(Use `python3 --version` on macOS/Linux if `python` is not mapped.)*

---

## How to Run

Run any lesson file from the repository root:

```bash
python 01_Basics.py
```
