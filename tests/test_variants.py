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