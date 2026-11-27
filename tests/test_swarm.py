"""Tests for pso/swarm.py. From the project folder, run:  pytest
Part 2 adds tests here."""
import numpy as np
import pytest
from pso import Swarm, Booth


# given: the dunder methods
def test_len_and_repr():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    assert len(swarm) == 12
    assert repr(swarm).startswith("Swarm(Booth(dim=2), n_particles=12, t=0, best=")


# given: one step, and the shapes of the swarm's arrays
def test_one_step():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    swarm.step()
    assert swarm.X.shape == (12, 2)
    assert swarm.p_val.shape == (12,)
    assert swarm.t == 1
    assert len(swarm.history) == 2
