# qalk

`qalk` re-exports NumPy's public API and adds degree-based trigonometric helpers.

## Install

```bash
uv add qalk
```

## Usage

```python
from qalk import *

print(sind(30))        # 0.5
print(cosd(60))        # 0.5
print(arcsind(0.5))    # 30.0
print(arctan2d(1, 1))  # 45.0
print(s(1234))         # 1.23e+03
print(s([1, 20, 300])) # [1.00e+00 2.00e+01 3.00e+02]
```

The regular NumPy symbols are also available through the same import:

```python
from qalk import array, pi, s, sin, sind
```

## Development

```bash
uv sync --extra dev
uv run pytest
uv build
```
