# AI log: ECE 105 project

Your name: Kevin O'Shea
Tools you used: Cluade
Date: 12/06/2026

## Entry 1 used doctstring to create class 

- My prompt:

Im writting a subclass from the parent class swarm. I will paste the paretn class swarm followed by my requirments and contraints for this class.
For the class LinearInertiaSwarm it needs to inheret from swarm, only needs __init__ and inertia, use the three paramteres w_start w_end and t_max, and implement the following linear inertia equation 
w = w_start - ( w_start - w_end ) * min (t , t_max ) / t_max. 

Parent class
class Swarm:
    """A swarm of particles searching for the minimum of f, an Objective.

    The state of the swarm, one row per particle (n particles, d = f.dim):
        X      positions, shape (n, d)
        V      velocities, shape (n, d)
        P      personal bests: the best position each particle has visited,
               shape (n, d)
        p_val  the values of f at those positions, shape (n,)
        g      the index of the particle with the best personal best of all:
               the swarm's best position is P[g], and its value is p_val[g]
        t      the number of steps taken so far
        history  the swarm's best value after each step: a list of t + 1
                 numbers, starting with the best value before the first step
    """

    def __init__(self, f, n_particles=30, w=0.729, c1=1.49445, c2=1.49445, seed=None):
        self.f = f
        self.w = w                      # inertia weight: how much velocity carries over
        self.c1 = c1                    # cognitive: pull toward the particle's own best
        self.c2 = c2                    # social: pull toward the swarm's best
        self.rng = np.random.default_rng(seed)     # the same seed gives the same run
        self.v_max = 0.2 * (f.upper - f.lower)     # largest step in any one coordinate
        n, d = n_particles, f.dim
        self.X = self.rng.uniform(f.lower, f.upper, size=(n, d))
        self.V = self.rng.uniform(-self.v_max, self.v_max, size=(n, d))
        self.P = self.X.copy()         # the best so far: where each particle starts
        self.p_val = f(self.X)
        self.g = np.argmin(self.p_val)
        self.t = 0
        self.history = [self.best_value()]

    def inertia(self):
        """The inertia weight for the next step. Here it is always w; a
        subclass can replace this method to change w as the search goes on."""
        return self.w

Varriant class 

class LinearInertiaSwarm(Swarm):
    """Part 3b. A Swarm whose inertia weight w falls in a straight line,
    from w_start at t = 0 to w_end at t = t_max, and then stays at w_end:
        w = w_start - (w_start - w_end) * min(t, t_max) / t_max
    A large w early keeps the particles moving, so they explore; a small w
    late slows them down, so they refine the best place found. (Y. Shi and
    R. Eberhart, "Empirical study of particle swarm optimization," Proc.
    Congress on Evolutionary Computation, pp. 1945-1950, 1999.)
    Everything else is inherited from Swarm: write only __init__ and inertia.
    Example: with the defaults, w is 0.9 at t = 0, 0.65 at t = 100, and 0.4
    at t = 200 and after.
    """

    def __init__(self, f, n_particles=30, w_start=0.9, w_end=0.4, t_max=200,
                 c1=1.49445, c2=1.49445, seed=None):
        # COMPLETE: call Swarm's __init__ (with w=w_start), then keep
        # w_start, w_end, and t_max as attributes. Delete the line below.
        raise NotImplementedError("Part 3b: LinearInertiaSwarm.__init__")

    def inertia(self):
        # COMPLETE: w for the swarm's current step, self.t. Delete the line below.
        raise NotImplementedError("Part 3b: LinearInertiaSwarm.inertia")

- Its answer (or a link):

Here's the completed class:
python
class LinearInertiaSwarm(Swarm):
    """Part 3b. A Swarm whose inertia weight w falls in a straight line,
    from w_start at t = 0 to w_end at t = t_max, and then stays at w_end:
        w = w_start - (w_start - w_end) * min(t, t_max) / t_max
    ...
    """

    def __init__(self, f, n_particles=30, w_start=0.9, w_end=0.4, t_max=200,
                 c1=1.49445, c2=1.49445, seed=None):
        super().__init__(f, n_particles=n_particles, w=w_start,
                         c1=c1, c2=c2, seed=seed)
        self.w_start = w_start
        self.w_end = w_end
        self.t_max = t_max

    def inertia(self):
        return self.w_start - (self.w_start - self.w_end) * min(self.t, self.t_max) / self.t_max
Notes:
super().__init__(..., w=w_start) passes w_start as the parent's w, so self.w is set sensibly and the parent's setup (positions, velocities, personal bests, history) happens as usual.
inertia() reads the swarm's current step count self.t, which the parent maintains, so no extra state is needed. The min(self.t, self.t_max) caps the schedule so w stays at w_end once t passes t_max.
Check against the docstring example (defaults): at t = 0, w = 0.9; at t = 100, w = 0.9 - 0.5 * 100/200 = 0.65; at t >= 200, w = 0.4. ✓

One thing to be aware of: this assumes the parent's step method calls self.inertia() rather than reading self.w directly. Since the parent's docstring says subclasses can override inertia to change w during the search, that should be the case, but if your results look like constant inertia, check that step uses self.inertia().

- What I accepted, changed, or rejected, and why; how I checked it:

I looked it to what it noted as far as it assuming "the parent's step method calls self.inertia() rather than reading self.w directly" and confirmed that the parent class runs self.w dirrectly in line 58 of swarm.py. I also verified that it instaciated the parent class using the supper method which takes all of the parent classes instances applying changes only to certain atributes. 


## Entry 2 Created tests using Doctstring 

- My prompt:
"Im writting a test block that test the three following parameters:
A. test the inertia as test is_inetrtia(): at the following t inertia pairs (0,0.9) (100,0.65) (200,0.4) (250,0.4)
B. Test the inheritance of the parent class using the isinstance method
C. cal the repr method on the object to ensure it starts with the string LinearInertiaSwarm"

- Its answer (or a link):

import numpy as np
A minimal stand-in Objective (use your real one if you have it)
class Sphere:
    dim = 2
    lower = -5.0
    upper = 5.0
    def __call__(self, X):
        return np.sum(X**2, axis=1)

def test_linear_inertia_swarm():
    s = LinearInertiaSwarm(Sphere(), seed=0)   # defaults: w_start=0.9, w_end=0.4, t_max=200

    # A. inertia at given t values
    for t, expected in [(0, 0.9), (100, 0.65), (200, 0.4), (250, 0.4)]:
        s.t = t
        got = s.inertia()
        assert np.isclose(got, expected), f"t={t}: expected {expected}, got {got}"

    # B. inheritance
    assert isinstance(s, Swarm), "LinearInertiaSwarm should be a Swarm"

    # C. repr starts with the class name
    assert repr(s).startswith("LinearInertiaSwarm"), f"repr was: {repr(s)}"

    print("All LinearInertiaSwarm tests passed.")

test_linear_inertia_swarm()

- What I accepted, changed, or rejected, and why; how I checked it:

I rejected this block of code as i saw a few issues:
A. it did not import the swarm or linear inertia swarm, simple fix i could of added on my own 
B. there is no need to create a seperate class sphere. It should of just used my existing class sphere. i added this into my next prompt 
C. there is no need for the test_linear_inertia_swarm() at the bottom. It should come from the command line call pytest


## Entry 3

- My prompt:
There were a few issues with the test block>
A. There is no need to create a seprete class sphere it already exists in functions.py as the following 
class Sphere(Objective):
    """f(x) = x_1^2 + x_2^2 + ... + x_dim^2: one smooth bowl.
    Box: -5.12 <= x_i <= 5.12. Minimum: f(0, ..., 0) = 0."""

    def __init__(self, dim=2):
        super().__init__(dim, -5.12, 5.12, np.zeros(dim), 0.0)

    def value(self, X):
        return np.sum(X**2, axis=1)                      # add across each row
B.there is no need for the test_linear_inertia_swarm() at the bottom. It should come from the command line call pytest

- Its answer (or a link):

import numpy as np

from pso import Swarm, LinearInertiaSwarm
from pso.functions import Sphere


def test_linear_inertia_swarm():
    s = LinearInertiaSwarm(Sphere(), seed=0)   # defaults: w_start=0.9, w_end=0.4, t_max=200

    # A. inertia at given t values
    for t, expected in [(0, 0.9), (100, 0.65), (200, 0.4), (250, 0.4)]:
        s.t = t
        got = s.inertia()
        assert np.isclose(got, expected), f"t={t}: expected {expected}, got {got}"

    # B. inheritance
    assert isinstance(s, Swarm), "LinearInertiaSwarm should be a Swarm"

    # C. repr starts with the class name and an opening parenthesis
    assert repr(s).startswith("LinearInertiaSwarm("), f"repr was: {repr(s)}"

- What I accepted, changed, or rejected, and why; how I checked it:

I accepted this block of tests. I checked to make sure its checking the instance of the linear swarm, its checking the repr which starts with LinearInertiaSwarm( and checks the intial values. I also check to make sure it is calling sphere from functions and not creating its own class sphere. finaly i checked to make sure its noot calling the test at the bottom. 

=============================================== test session starts ===============================================
platform darwin -- Python 3.14.7, pytest-9.1.1, pluggy-1.6.0 -- /opt/anaconda3/envs/ece105/bin/python
cachedir: .pytest_cache
rootdir: /Users/kevinoshea/Desktop/ECE-105-project1/ECE-105-project1-1
configfile: pyproject.toml
collected 1 item                                                                                                  

tests/test_variants.py::test_linear_inertia_swarm PASSED                                                    [100%]

================================================ 1 passed in 0.13s ================================================