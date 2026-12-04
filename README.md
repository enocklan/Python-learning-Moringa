# Python Learning – Moringa

A collection of Python scripts I wrote while learning the language at Moringa School. Each file focuses on one concept, and the repo ends with a small inventory project that ties several of them together.

## Topics Covered

| File | Concept |
| --- | --- |
| `arithmeticOper.py` | Arithmetic operators |
| `assign-multiple-values.py` | Assigning multiple values to variables |
| `conditionstatement.py` | Conditional statements (`if`, `elif`, `else`) |
| `files.py` | File handling: read, append, overwrite, create, delete |
| `global-variable.py` | Global variables and scope |
| `list.py` | Working with lists |
| `my_string.py` | String basics and operations |
| `names.py` | Practice with names and string handling |
| `while.py`, `whileloop.py` | `while` loops |
| `pizza_order_cost.py` | Calculating a pizza order total |
| `custom.py`, `index.py` | General practice scripts |

## File Handling

`files.py` practices the four file modes, using `with open(...)` so files are closed automatically:

| Mode | Meaning |
| --- | --- |
| `"r"` | Read (default). Error if the file does not exist |
| `"a"` | Append. Creates the file if it does not exist |
| `"w"` | Write. Creates the file if it does not exist, and **overwrites** existing content |
| `"x"` | Create. Error if the file already exists |

It also covers `read()`, `read(n)`, `readline()`, looping over lines, checking a file with `os.path.exists()`, deleting it with `os.remove()`, and handling errors with `try`/`except`.

The script reads `names.txt` and creates then deletes `names_list.txt`, so run it from its own folder.

## Inventory Project

A small command-line inventory program that brings together file handling, JSON and logging.

| File | Purpose |
| --- | --- |
| `inventory.py` | Main program |
| `inventory.json` | Stores the inventory data |
| `inventory.log` | Log file written by the program |

Run it from the project folder so it can find `inventory.json`:

```bash
python3 inventory.py
```

## Getting Started

**Requirements:** Python 3.8 or newer.

```bash
# Clone the repository
git clone https://github.com/enocklan/Python-learning-Moringa.git
cd Python-learning-Moringa

# Run any script
python3 arithmeticOper.py
```

## Notes

- Avoid naming your files after Python standard library modules (for example `string.py` or `logging.py`). They shadow the real module and cause confusing import errors. I ran into this while writing my code, which is why the strings file here is called `my_string.py`.
- This repo is for learning, so the code favours simplicity over polish.

## Author

**Enock Kipkirui Langat**
GitHub: [@enocklan](https://github.com/enocklan)