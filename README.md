# Technical Interview Prep - Python

This repository contains Python solutions to coding interview problems (e.g., LeetCode-style).  
Each problem is self-contained in its own folder with a `solution.py` and `test_*.py`.

---

## Folder structure

```

problems/
├── coin_change/
│ ├── **init**.py
│ ├── solution.py
│ └── test_solution.py
├── two_sum/
│ ├── **init**.py
│ ├── solution.py
│ └── test_solution.py
...

```

---

## Setup

1. Install Poetry (if not installed):

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

2. Install dependencies:

```bash
poetry install
```

---

## Running tests

Run all tests:

```bash
poetry run pytest
```

Run tests for a specific problem:

```bash
poetry run pytest problems/coin_change/test_solution.py -v
```

---

## Adding a new problem

1. Create a new folder under `problems/`:

```bash
mkdir problems/my_new_problem
touch problems/my_new_problem/{__init__.py,solution.py,test_solution.py}
```

2. Implement the solution in `solution.py`.

3. Add test cases in `test_solution.py`:

```python
from .solution import my_function
import pytest

def test_basic():
    assert my_function(input) == expected

@pytest.mark.parametrize("input,expected", [
    (input1, expected1),
    (input2, expected2),
])
def test_param(input, expected):
    assert my_function(input) == expected
```

4. Run tests:

```bash
poetry run pytest problems/my_new_problem/test_solution.py -v
```

---

## Formatting & Linting

- Format all code:

```bash
poetry run black problems
poetry run isort problems
```

- Run static type checks:

```bash
poetry run mypy problems
```

- Run flake8 linting:

```bash
poetry run flake8 problems
```

## Notes

- Test files must be named `test_*.py` for pytest discovery.
- Test functions must start with `test_`.
- Each problem folder is fully isolated for easy practice.

## VSCode integration

Run:

```bash
poetry env info --path
```

- This prints the full path to the virtual environment that Poetry created for this project.
- Copy this path into **VSCode → Python: Select Interpreter**.
