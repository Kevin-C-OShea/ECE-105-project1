# AI log: ECE 105 project

Your name: Kevin O'Shea 
Tools you used: Cluade
- Date 12/6/2026 

Add an entry each time you use an AI tool for the project, in any part. Paste the prompt and the
answer (or a link to the shared conversation), then say what you did with it. Short is fine; honest
is required. Using AI without logging it is an academic integrity violation (syllabus).

## Entry 1

- My prompt:

Im writting a class in python that will be a subclass of its parent class objective. I have given the parent class Objective followed by the doc string for class Ackley. Class ackley should accept an input vector x which is the dim cordinates, calculate the means, substitus both into the equation and return the numerical value represeting the fuctions output. 

Here is the class objectives along with its atributes and associated data:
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

here is the doctstring and header for the class 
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
        # COMPLETE: call Objective's __init__, as Rastrigin does (then delete the line below)
        raise NotImplementedError("Part 3a: Ackley.__init__")

    def value(self, X):
        # COMPLETE: one value per row of X, with no loop (then delete the line below)
        raise NotImplementedError("Part 3a: Ackley.value")



- Its answer (or a link):
Here's the completed class. Since Objective.__call__ already reshapes input to a 2-D array of shape (n, dim), value only needs to handle that shape and compute one result per row using vectorized NumPy (no loop).
python
import numpy as np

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
How it works
__init__: calls the parent with dim, the box limits (lower = -32.768, upper = 32.768), x_min as a vector of dim zeros, and f_min = 0.0. The parent converts x_min to a float array itself.
value: X has shape (n, dim), so axis=1 averages across the coordinates of each point, giving one m2 and one mc per row. The formula is then applied to those arrays elementwise, so the result is a length-n array with one function value per input point.
Quick check
python
f = Ackley()
print(f([1, 1]))          # [3.62538494]
print(f([0, 0]))          # [~4.4e-16] (zero up to floating-point rounding)
print(f([[1, 1], [0, 0]]))  # two values, one per row
Note that f([0, 0]) may print a tiny number like 4.44e-16 instead of exactly 0 because of floating-point rounding in exp and cos. That's normal, so if you write tests, compare with np.isclose or np.testing.assert_allclose rather than ==.


- What I accepted, changed, or rejected, and why; how I checked it:

## Entry 2
- My prompt:

Im writting the class Rosenbrock now, it also is a subclass of objective. The doctstring is followed below but here are some of the requiremnts for this class. It must accpet the input array, compare each ccordinate with the one following it, perform the two calculatins (100(x(i-1)-xi^2)^2 and (1-xi)^2), sum accross all pairs, and return the scalar for each input point. In addition it should not just itterate over individual points, use numpy array slicing and vectorized calculations. 

   """Part 3a. The Rosenbrock function in dim dimensions:
        f(x) = sum for i = 1..dim-1 of 100 (x_(i+1) - x_i^2)^2 + (1 - x_i)^2
    A long, curved, nearly flat valley: easy to fall into, slow to follow.
    Box: -5 <= x_i <= 10. Minimum: f(1, ..., 1) = 0.
    Examples, in two dimensions: f(0, 0) = 1, f(-1, 1) = 4, f(2, 2) = 401.
    Hint: X[:, 1:] holds x_2..x_dim of every point, and X[:, :-1] holds
    x_1..x_(dim-1).
    """

    def __init__(self, dim=2):
        # COMPLETE: call Objective's __init__ (then delete the line below)
        raise NotImplementedError("Part 3a: Rosenbrock.__init__")

    def value(self, X):
        # COMPLETE: one value per row of X, with no loop (then delete the line below)
        raise NotImplementedError("Part 3a: Rosenbrock.value")


- Its answer (or a link):

Note that the docstring formula uses (x_(i+1) - x_i^2), which is the standard Rosenbrock form. Your description wrote x(i-1) - xi^2, but the docstring's version is the one that matches its examples (e.g. f(0, 0) = 1), so that's what this implements.
python
import numpy as np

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
How it works
__init__: passes dim, the box (lower = -5, upper = 10), x_min as a vector of dim ones, and f_min = 0.0 to the parent.
value: the two slices line up each coordinate with the one after it, so x_curr and x_next both have shape (n, dim-1). The formula is applied elementwise to every pair of every point at once, and np.sum(..., axis=1) adds up the pairs within each row, giving a length-n array.
Quick check
python
f = Rosenbrock()
print(f([0, 0]))    # [1.]
print(f([-1, 1]))   # [4.]
print(f([2, 2]))    # [401.]
print(f([1, 1]))    # [0.]
print(Rosenbrock(dim=4)([1, 1, 1, 1]))   # [0.]
These match the docstring examples. Rosenbrock needs dim >= 2, since with dim = 1 there are no pairs and the sum would be empty (returning 0 for every input).


- What I accepted, changed, or rejected, and why; how I checked it:

I rejected the claim of the extra () as i put it their to seperate the formula from the prompt.

I checked to make sure the answer used array slicing for value, for example cluade provided. 

        x_next = X[:, 1:]     # x_2 .. x_dim of every point
        x_curr = X[:, :-1]    # x_1 .. x_(dim-1) of every point

This is the correct way to perform the numpy slicing were the dim for every cordinate and the previous one are be calculated and stored. I also checked how the results were being calculated, the assigment requires the calculations to be preformed using vectorization rather than itterating over the cordinates. The return statement  return np.sum(terms, axis=1) accomplishes this by summing the calculated terms across each row returning the scalar result. After reviewing the code and the methods used i implemented the changes into the program and then verfied by running pytest. 

## Entry 3

- My prompt:
Im now writtng the unit tests for class Ackley. No tests can use == but should use allclose and assert to test floats. I have updated my __init__.py so it now sees ackley and rosenbrock form pso. For the test it must meet the three requirments, match the outputs given the provided eaxamples, must test the minimum in all dimensions and test the shape of the result. 

  Box: -32.768 <= x_i <= 32.768. Minimum: f(0, ..., 0) = 0.
  Example: at (1, 1), m2 = 1 and mc = 1, so f = 20 - 20 exp(-0.2) = 3.6253849...

This is for class rosenbrock, i will also need a set of unit tests for it that same requirments. here is the example it must test against.

    Box: -5 <= x_i <= 10. Minimum: f(1, ..., 1) = 0.
    Examples, in two dimensions: f(0, 0) = 1, f(-1, 1) = 4, f(2, 2) = 401.

The tests must be seperate of each other and perserve existing tests. 

- Its answer (or a link):

python
# ---------------------------------------------------------------- Ackley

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


# ------------------------------------------------------------ Rosenbrock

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

No float ==: the only comparison with == is on shape, which is a tuple of integers, the same pattern your existing test_one_per_row uses. Every float comparison goes through np.allclose.
Ackley example: the second assertion needs rtol=1e-6 because the docstring value 3.6253849 is cut off after seven decimals.
Tolerance at the minimum: atol=1e-12 is kept for Ackley, whose value at the origin is about 4e-16 instead of exactly 0. np.allclose has a default atol of 1e-8, so Rosenbrock would pass without it, but it does no harm.
Box bounds: the shape tests draw points from f.lower to f.upper, so they follow the box set in each __init__ rather than hard-coded numbers.
Existing tests: nothing above touches your current tests, so append this block below test_invailid_input.


- What I accepted, changed, or rejected, and why; how I checked it:

First, I checked to make sure the tests provided were testing the examples given in the docstrings. Next, I checked that the tests were written in a way that minimizes errors, including using np.allclose rather than == for floating-point comparisons. I recognized that the second Ackley assertion was redundant, but since it did not introduce any additional errors, I left it as is. Lastly, I checked the code against my class implementations to make sure the arguments and attribute names matched.

All changes for part three have been accpeted after all pytest passed.

============================================ test session starts ============================================
platform darwin -- Python 3.14.7, pytest-9.1.1, pluggy-1.6.0
rootdir: /Users/kevinoshea/Desktop/ECE-105-project1/ECE-105-project1-1
configfile: pyproject.toml
testpaths: tests
collected 18 items                                                                                          

tests/test_functions.py ...........                                                                   [ 61%]
tests/test_swarm.py .......                                                                           [100%]

============================================ 18 passed in 0.15s =============================================
(ece105) kevinoshea@Mac ECE-105-project1-1 % 
