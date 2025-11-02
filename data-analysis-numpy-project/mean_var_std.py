import numpy as np


def calculate(list_of_nine_digits):
    """
    Menghitung mean, variance, standard deviation, max, min, dan sum
    dari elemen, baris, dan kolom matriks 3x3.

    Mengembalikan dictionary dengan format yang diminta, dan memastikan
    bahwa semua nilai dalam dictionary adalah Python native types (list
    atau scalar), bukan numpy types.
    """
    if len(list_of_nine_digits) != 9:
        raise ValueError("List must contain nine numbers.")

    arr = np.array(list_of_nine_digits).reshape(3, 3)

    def _to_py(x):
        """Convert numpy scalars/arrays to native Python types.

        - np.ndarray -> list
        - np.generic -> native scalar via .item()
        - plain Python values are returned as-is
        """
        if isinstance(x, np.ndarray):
            return x.tolist()
        if isinstance(x, np.generic):
            return x.item()
        return x

    calculations = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum
    }

    result = {}

    for name, func in calculations.items():
        axis0 = _to_py(func(arr, axis=0))  # columns
        axis1 = _to_py(func(arr, axis=1))  # rows
        flattened = _to_py(func(arr.flatten()))
        # Order: [axis0 (columns), axis1 (rows), flattened]
        result[name] = [axis0, axis1, flattened]

    return result
