# Python Learning – Moringa

A collection of Python scripts I wrote while learning the language at Moringa School. Each file focuses on one concept, and the repo ends with a small inventory project that ties several of them together.

## Topics Covered

| File | Concept |
| --- | --- |
| `arithmeticOper.py` | Arithmetic operators |
| `assign-multiple-values.py` | Assigning multiple values to variables |
| `conditionstatement.py` | Conditional statements (`if`, `elif`, `else`) |
| `global-variable.py` | Global variables and scope |
| `list.py` | Working with lists |
| `my_string.py` | String basics and operations |
| `names.py` | Practice with names and string handling |
| `while.py`, `whileloop.py` | `while` loops |
| `pizza_order_cost.py` | Calculating a pizza order total |
| `custom.py`, `index.py` | General practice scripts |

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

- Avoid naming your files after Python standard library modules (for example `string.py` or `logging.py`). They shadow the real module and cause confusing import errors. That's why the strings file here is called `my_string.py`.(this a problem i encountered while writing my code )
- This repo is for learning, so the code favours simplicity over polish.

## Author

**Enock Kipkirui Langat**
GitHub: [@enocklan](https://github.com/enocklan)