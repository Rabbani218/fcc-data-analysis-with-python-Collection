import pytest
import unittest
from mean_var_std import calculate

# Test data
EXAMPLE_INPUT = [0, 1, 2, 3, 4, 5, 6, 7, 8]
EXPECTED_OUTPUT = {
    'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
    'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
    'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
    'max': [[6, 7, 8], [2, 5, 8], 8],
    'min': [[0, 1, 2], [0, 3, 6], 0],
    'sum': [[9, 12, 15], [3, 12, 21], 36]
}

# Pytest style tests
def test_calculate_returns_correct_result():
    """Test that calculate() returns the expected dictionary for sample input."""
    result = calculate(EXAMPLE_INPUT)
    assert result == EXPECTED_OUTPUT

def test_calculate_raises_on_short_list():
    """Test that calculate() raises ValueError for lists shorter than 9 elements."""
    with pytest.raises(ValueError) as excinfo:
        calculate([1, 2, 3])
    assert str(excinfo.value) == "List must contain nine numbers."

# Unittest style tests (maintains compatibility)
class TestMeanVarStd(unittest.TestCase):
    def test_calculate_example(self):
        """Unittest style test for calculate() with sample input."""
        result = calculate(EXAMPLE_INPUT)
        self.assertEqual(result, EXPECTED_OUTPUT)

    def test_invalid_input_length_raises(self):
        """Unittest style test for ValueError on short input."""
        with self.assertRaises(ValueError) as cm:
            calculate([1, 2, 3])
        self.assertEqual(str(cm.exception), "List must contain nine numbers.")

if __name__ == '__main__':
    unittest.main()