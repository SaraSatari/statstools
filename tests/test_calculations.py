import numpy as np

from statstools import descriptive_stats


def test_descriptive_stats_with_positive_integers():
    numbers = [1, 2, 3, 4, 5]

    result = descriptive_stats(numbers)

    assert result["mean"] == np.mean(numbers)
    assert result["standard_deviation"] == np.std(numbers)


def test_descriptive_stats_with_negative_and_float_values():
    numbers = [-2.5, -1, 0.5, 3.0]

    result = descriptive_stats(numbers)

    assert result["mean"] == np.mean(numbers)
    assert result["standard_deviation"] == np.std(numbers)
