# arshan-lib

A simple Python utility library and CLI calculator by Arshan.

## Installation

Install locally in editable mode from the project root:

```bash
pip install -e .
```

## CLI Usage

```bash
arshan-lib --version
arshan-lib add 100 200
arshan-lib subtract 20 10
arshan-lib multiply 10 5
arshan-lib divide 20 4
```

## Python Usage

```python
from arshan_lib import add, subtract, multiply, divide, __version__

print(__version__)
print(add(10, 20))
print(subtract(20, 10))
print(multiply(10, 5))
print(divide(20, 4))
```

## Running Tests

```bash
pip install pytest
pytest -v
```

## License

MIT
