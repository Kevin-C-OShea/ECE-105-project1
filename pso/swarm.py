"""The particle swarm: one class, Swarm, that keeps the state of every
particle in NumPy arrays, one row per particle, and moves them all at once.

Particle swarm optimization: J. Kennedy and R. Eberhart, "Particle swarm
optimization," Proc. IEEE Int'l Conf. on Neural Networks, pp. 1942-1948,
1995. Inertia weight w: Y. Shi and R. Eberhart, "A modified particle swarm
optimizer," Proc. IEEE Int'l Conf. on Evolutionary Computation, pp. 69-73,
1998. Default w, c1, c2: R. Eberhart and Y. Shi, "Comparing inertia weights
and constriction factors in particle swarm optimization," Proc. Congress on
Evolutionary Computation, pp. 84-88, 2000.
"""
import numpy as np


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
        self.P = self.X.copy()          # the best so far: where each particle starts
        self.p_val = f(self.X)
        self.g = np.argmin(self.p_val)
        self.t = 0
        self.history = [self.best_value()]

    def __len__(self):
        """len(swarm): the number of particles."""
        return len(self.X)

    def __repr__(self):
        return (f"{type(self).__name__}({self.f!r}, n_particles={len(self)}, "
                f"t={self.t}, best={self.best_value():.4g})")

    def inertia(self):
        """The inertia weight for the next step. Here it is always w; a
        subclass can replace this method to change w as the search goes on."""
        return self.w

    def step(self):
        """Move every particle once, then update the personal bests and g."""
        r1 = self.rng.random(self.X.shape)          # fresh random numbers in [0, 1),
        r2 = self.rng.random(self.X.shape)          # one per particle per coordinate
        p_g = self.P[self.g]                        # the swarm's best position
        self.V = (self.inertia() * self.V
                  + self.c1 * r1 * (self.P - self.X)
                  + self.c2 * r2 * (p_g - self.X))
        self.V = np.clip(self.V, -self.v_max, self.v_max)
        self.X = np.clip(self.X + self.V, self.f.lower, self.f.upper)
        values = self.f(self.X)
        better = values < self.p_val                # which particles beat their best
        self.P[better] = self.X[better]
        self.p_val[better] = values[better]
        self.g = np.argmin(self.p_val)
        self.t += 1
        self.history.append(self.best_value())

    def run(self, n_iter):
        """Take n_iter steps; return the swarm's best (position, value)."""
        for _ in range(n_iter):
            self.step()
        return self.best()

    def best(self):
        """The swarm's best position so far, and its value."""
        return self.P[self.g].copy(), self.best_value()

    def best_value(self):
        """The swarm's best value so far, as a Python float."""
        return float(self.p_val[self.g])
