"""Tests for pso/functions.py. From the project folder, run:  pytest
(pyproject.toml tells pytest to look in tests/, and where to find pso.)
Part 2 adds tests here; so does Part 3a, for Ackley and Rosenbrock."""
import numpy as np
import pytest
from pso import Sphere, Booth, Rastrigin


# given: values worked out by hand
def test_booth_by_hand():
    f = Booth()
    # at (0, 0): (0 + 0 - 7)^2 + (0 + 0 - 5)^2 = 49 + 25 = 74
    # at (1, 3): (1 + 6 - 7)^2 + (2 + 3 - 5)^2 = 0
    assert f([[0, 0], [1, 3]]) == pytest.approx([74, 0])


def test_sphere_by_hand():
    f = Sphere(dim=3)
    assert f([1, 2, 3]) == pytest.approx([14])     # one point: 1 + 4 + 9
