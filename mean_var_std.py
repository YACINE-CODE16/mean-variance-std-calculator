import numpy as np


def calculate(list_of_numbers):
    """
    Calculate mean, variance, standard deviation, max, min, and sum
    of rows, columns, and elements in a 3x3 matrix.

    Args:
        list_of_numbers: A list containing 9 digits

    Returns:
        Dictionary containing statistics along both axes and flattened

    Raises:
        ValueError: If list contains less than 9 elements
    """
    if len(list_of_numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    # Convert list to 3x3 numpy array
    matrix = np.array(list_of_numbers).reshape(3, 3)

    # Calculate statistics
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),
            matrix.mean(axis=1).tolist(),
            matrix.mean().item()
        ],
        'variance': [
            matrix.var(axis=0).tolist(),
            matrix.var(axis=1).tolist(),
            matrix.var().item()
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),
            matrix.std(axis=1).tolist(),
            matrix.std().item()
        ],
        'max': [
            matrix.max(axis=0).tolist(),
            matrix.max(axis=1).tolist(),
            matrix.max().item()
        ],
        'min': [
            matrix.min(axis=0).tolist(),
            matrix.min(axis=1).tolist(),
            matrix.min().item()
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),
            matrix.sum(axis=1).tolist(),
            matrix.sum().item()
        ]
    }

    return calculations
