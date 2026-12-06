"""Test functions for an optimizer: functions whose minimum we already know.

Each one is a class, and all of them inherit from one base class, Objective.
An Objective is called on many points at once: a 2-D NumPy array with one
point per row, shape (n, dim). It returns a 1-D array of n values, one per
row. A single point is one row: f([1, 3]) returns an array of one value.

Formulas and boxes: S. Surjanovic and D. Bingham, Virtual Library of
Simulation Experiments, https://www.sfu.ca/~ssurjano/optimization.html
"""
import numpy as np


class Objective:
    """A function to minimize over a box, lower <= x_i <= upper, i = 1..dim.

    Attributes:
        dim:          the number of coordinates of a point
        lower, upper: the box, the same in every coordinate
        x_min:        a point where the minimum is (a NumPy array of dim numbers)
        f_min:        the minimum value, f(x_min)
    Each subclass calls Objective's __init__ and defines value(X), its formula.
    """

    def __init__(self, dim, lower, upper, x_min, f_min):
        self.dim = dim
        self.lower = lower
        self.upper = upper
        self.x_min = np.array(x_min, dtype=float)
        self.f_min = f_min

    def __call__(self, X):
        """f(X) runs this method: one value of the formula per row of X."""
        X = np.atleast_2d(np.array(X, dtype=float))      # one point -> one row
        if X.shape[1] != self.dim:
            raise ValueError(f"{self!r} takes points with {self.dim} coordinates, "
                             f"not {X.shape[1]}")
        return self.value(X)

    def value(self, X):
        """The formula, for a 2-D array X of shape (n, dim). Each subclass
        replaces this method with its own."""
        raise NotImplementedError(f"{type(self).__name__} has no value method")

    def __repr__(self):
        # type(self).__name__ is the name of the object's class: Booth, Rastrigin, ...
        return f"{type(self).__name__}(dim={self.dim})"


class Sphere(Objective):
    """f(x) = x_1^2 + x_2^2 + ... + x_dim^2: one smooth bowl.
    Box: -5.12 <= x_i <= 5.12. Minimum: f(0, ..., 0) = 0."""

    def __init__(self, dim=2):
        super().__init__(dim, -5.12, 5.12, np.zeros(dim), 0.0)

    def value(self, X):
        return np.sum(X**2, axis=1)                      # add across each row


class Booth(Objective):
    """f(x, y) = (x + 2y - 7)^2 + (2x + y - 5)^2, in two dimensions only.
    Box: -10 <= x, y <= 10. Minimum: f(1, 3) = 0."""

    def __init__(self):
        super().__init__(2, -10.0, 10.0, [1.0, 3.0], 0.0)

    def value(self, X):
        x = X[:, 0]                                      # first coordinate of every point
        y = X[:, 1]
        return (x + 2 * y - 7)**2 + (2 * x + y - 5)**2


class Rastrigin(Objective):
    """f(x) = 10 dim + sum over i of (x_i^2 - 10 cos(2 pi x_i)): a bowl
    covered in bumps, with a local minimum near every point of whole numbers.
    Box: -5.12 <= x_i <= 5.12. Minimum: f(0, ..., 0) = 0."""

    def __init__(self, dim=2):
        super().__init__(dim, -5.12, 5.12, np.zeros(dim), 0.0)

    def value(self, X):
        return 10 * self.dim + np.sum(X**2 - 10 * np.cos(2 * np.pi * X), axis=1)


class Ackley(Objective):
    """Part 3a. The Ackley function in dim dimensions:
        f(x) = -20 exp(-0.2 sqrt(m2)) - exp(mc) + 20 + e
    where m2 is the mean of the x_i^2, and mc is the mean of the
    cos(2 pi x_i), over i = 1..dim; e = 2.71828... (np.e).
    A nearly flat plain full of small dips, with one deep hole at 0.
    Box: -32.768 <= x_i <= 32.768. Minimum: f(0, ..., 0) = 0.
    Example: at (1, 1), m2 = 1 and mc = 1, so f = 20 - 20 exp(-0.2)
    = 3.6253849...
    """

    def __init__(self, dim=2):
        super().__init__(dim, -32.768, 32.768, np.zeros(dim), 0.0)

    def value(self, X):
        m2 = np.mean(X**2, axis=1)                    # mean of x_i^2 for each row
        mc = np.mean(np.cos(2 * np.pi * X), axis=1)   # mean of cos(2 pi x_i) for each row
        return -20 * np.exp(-0.2 * np.sqrt(m2)) - np.exp(mc) + 20 + np.e


class Rosenbrock(Objective):
    """Part 3a. The Rosenbrock function in dim dimensions:
        f(x) = sum for i = 1..dim-1 of 100 (x_(i+1) - x_i^2)^2 + (1 - x_i)^2
    A long, curved, nearly flat valley: easy to fall into, slow to follow.
    Box: -5 <= x_i <= 10. Minimum: f(1, ..., 1) = 0.
    Examples, in two dimensions: f(0, 0) = 1, f(-1, 1) = 4, f(2, 2) = 401.
    Hint: X[:, 1:] holds x_2..x_dim of every point, and X[:, :-1] holds
    x_1..x_(dim-1).
    """

    def __init__(self, dim=2):
        super().__init__(dim, -5, 10, np.ones(dim), 0.0)

    def value(self, X):
        x_next = X[:, 1:]     # x_2 .. x_dim of every point
        x_curr = X[:, :-1]    # x_1 .. x_(dim-1) of every point
        terms = 100 * (x_next - x_curr**2)**2 + (1 - x_curr)**2
        return np.sum(terms, axis=1)   # sum over the pairs, one value per row
