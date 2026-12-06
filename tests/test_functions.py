"""Tests for pso/functions.py. From the project folder, run:  pytest
(pyproject.toml tells pytest to look in tests/, and where to find pso.)
Part 2 adds tests here; so does Part 3a, for Ackley and Rosenbrock."""
import numpy as np
import pytest
from pso import Sphere, Booth, Rastrigin, Ackley, Rosenbrock


# given: values worked out by hand
def test_booth_by_hand():
    f = Booth()
    # at (0, 0): (0 + 0 - 7)^2 + (0 + 0 - 5)^2 = 49 + 25 = 74
    # at (1, 3): (1 + 6 - 7)^2 + (2 + 3 - 5)^2 = 0
    assert f([[0, 0], [1, 3]]) == pytest.approx([74, 0])


def test_sphere_by_hand():
    f = Sphere(dim=3)
    assert f([1, 2, 3]) == pytest.approx([14])     # one point: 1 + 4 + 9

"""" test known minimum: for each of Sphere(3), Booth(), and Rastrigin(4), the value at
f.x min is f.f min (up to rounding)."""
def test_known_min():
    for f in (Sphere(dim=3), Booth(), Rastrigin(dim=4)):
        assert np.isclose(f(f.x_min), f.f_min)

"""test one value per row: for each of the same three functions, 7 random points in its
box (an array of shape (7, f.dim)) give an array of 7 values, shape (7,)."""

def test_one_per_row():
    for f in (Sphere(dim=3), Booth(), Rastrigin(dim=4)):
        points = np.random.uniform(f.lower, f.upper, size=(7, f.dim))
        values = f(points)

        assert values.shape ==(7,)

def test_invailid_input():
    f = Sphere(dim=3)
    with pytest.raises(ValueError):
        f([1,2,3,4])


## tests added in part 3  ##

def test_ackley_examples():
    # at (1, 1): m2 = 1, mc = 1, so f = 20 - 20 exp(-0.2) = 3.6253849...
    f = Ackley()
    assert np.allclose(f([1, 1]), 20 - 20 * np.exp(-0.2))
    assert np.allclose(f([1, 1]), 3.6253849, rtol=1e-6)


def test_ackley_minimum_5d():
    # f(0, ..., 0) = 0 (up to rounding)
    f = Ackley(dim=5)
    assert np.allclose(f(np.zeros(5)), 0.0, atol=1e-12)
    assert np.allclose(f(f.x_min), f.f_min, atol=1e-12)


def test_ackley_shape():
    # several points: one value per row
    f = Ackley(dim=5)
    X = np.random.uniform(f.lower, f.upper, size=(7, 5))
    assert f(X).shape == (7,)


def test_rosenbrock_examples():
    # in two dimensions: f(0, 0) = 1, f(-1, 1) = 4, f(2, 2) = 401
    f = Rosenbrock()
    assert np.allclose(f([[0, 0], [-1, 1], [2, 2]]), [1.0, 4.0, 401.0])


def test_rosenbrock_minimum_5d():
    # f(1, ..., 1) = 0
    f = Rosenbrock(dim=5)
    assert np.allclose(f(np.ones(5)), 0.0, atol=1e-12)
    assert np.allclose(f(f.x_min), f.f_min, atol=1e-12)


def test_rosenbrock_shape():
    # several points: one value per row
    f = Rosenbrock(dim=5)
    X = np.random.uniform(f.lower, f.upper, size=(7, 5))
    assert f(X).shape == (7,)