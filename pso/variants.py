"""Swarm variants: subclasses of Swarm that change one thing about it."""
from pso.swarm import Swarm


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
