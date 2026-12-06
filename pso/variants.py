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
        super().__init__(f, n_particles=n_particles, w=w_start,
                         c1=c1, c2=c2, seed=seed)
        self.w_start = w_start
        self.w_end = w_end
        self.t_max = t_max


    def inertia(self):
         return self.w_start - (self.w_start - self.w_end) * min(self.t, self.t_max) / self.t_max
