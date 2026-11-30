"""Tests for pso/swarm.py. From the project folder, run:  pytest
Part 2 adds tests here."""
import numpy as np
import pytest
from pso import Swarm, Booth, Rastrigin, Sphere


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

""""test in bounds: a swarm on Rastrigin(3); after each of 50 steps, every coordinate of
every position is in the box, and every coordinate of every velocity is between -v max
and v max."""

def test_in_bounds():
    swarm = Swarm(Rastrigin(dim=3))

    for _ in range(50):
        swarm.step()

        assert np.all(swarm.X >= swarm.f.lower)
        assert np.all(swarm.X <= swarm.f.upper)

        assert np.all(swarm.V >= swarm.f.lower)
        assert np.all(swarm.V <= swarm.f.upper)
    

""""test history never increases: after 50 steps, history has 51 values,
 and none is larger than the one before it."""

def test_history():
    swarm = Swarm(Rastrigin(dim=3))

    for _ in range(50):
        swarm.step()

    assert len(swarm.history) == 51
    assert np.all(np.diff(swarm.history) <=0 )

""""test same seed same result: two swarms with the same function and the same seed,
after 20 steps each, have the same history; a third, with a different seed, has a different
one."""

def test_same_speed():
    swarm1 = Swarm(Rastrigin(dim=3), seed=7)
    swarm2 = Swarm(Rastrigin(dim=3), seed=7)
    swarm3 = Swarm(Rastrigin(dim=3), seed=42)

    for _ in range(20):
        swarm1.step()
        swarm2.step()
        swarm3.step()
    
    assert np.array_equal(swarm1.history, swarm2.history)
    assert not np.array_equal(swarm1.history, swarm3.history)

"""test finds sphere minimum: Swarm(Sphere(2), seed=1), after 100 steps, has a best
value below 10e-8, and a best position within 10e-4 of (0,0)."""

def test_sphere_min():
    swarm = Swarm(Sphere(dim=2), seed=1)
    swarm.run(100)

    best_position, best_value = swarm.best()

    assert best_value < 1e-8
    assert np.allclose(best_position, (0,0), atol=1e-4)

""" test to see if modifying the returned best doe not modify the swarms stored pwersonal best"""
def test_no_change_pls():
    swarm = Swarm(Rastrigin(dim=3))

    original = swarm.P[swarm.g].copy()
    best_position, _ = swarm.best()
    best_position[:] = 999

    assert np.array_equal(swarm.P[swarm.g], original)