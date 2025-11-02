# Mean-Variance-Standard Deviation Calculator

A Python project that calculates mean, variance, standard deviation, max, min, and sum for a 3x3 matrix, using NumPy.

## Description

This calculator takes a list of 9 numbers as input, converts it into a 3x3 matrix, and performs statistical calculations along different axes:
- Columns (axis=0)
- Rows (axis=1)
- Flattened matrix

## Requirements

- Python 3.x
- NumPy
- pytest (optional, for running tests)

Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```python
from mean_var_std import calculate

# Example usage
result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
```

The function returns a dictionary with the following format:
```python
{
  'mean': [axis0, axis1, flattened],
  'variance': [axis0, axis1, flattened],
  'standard deviation': [axis0, axis1, flattened],
  'max': [axis0, axis1, flattened],
  'min': [axis0, axis1, flattened],
  'sum': [axis0, axis1, flattened]
}
```

Where:
- axis0 = columns [col1, col2, col3]
- axis1 = rows [row1, row2, row3]
- flattened = single value for entire matrix

## Running Tests

Using unittest:
```bash
python test_module.py
```

Using pytest:
```bash
pytest test_module.py -v
```

## Error Handling

The function will raise a ValueError if the input list doesn't contain exactly 9 numbers:
```python
try:
    calculate([1, 2, 3])  # Too few numbers
except ValueError as e:
    print(e)  # "List must contain nine numbers."
```

## Example Output

For input `[0, 1, 2, 3, 4, 5, 6, 7, 8]`:
```python
{
  'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
  'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
  'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
  'max': [[6, 7, 8], [2, 5, 8], 8],
  'min': [[0, 1, 2], [0, 3, 6], 0],
  'sum': [[9, 12, 15], [3, 12, 21], 36]
}
```