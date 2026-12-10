import numpy as np


def descriptive_stats(numbers: list) -> dict:
    """Calculate the mean and standard deviation of a list of numbers.

    Args:
        numbers: A list of numeric values to summarize.

    Returns:
        A dictionary containing the mean and standard deviation.
    """
    return {
        "mean": np.mean(numbers),
        "standard_deviation": np.std(numbers),
    }
