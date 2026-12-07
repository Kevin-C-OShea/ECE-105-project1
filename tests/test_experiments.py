import numpy as np

from pso import Swarm, run_trials, summarize
from pso.functions import Sphere


def test_run_trials():
    f = Sphere(2)
    histories = run_trials(Swarm, f, [1, 2, 3], 50)

    # Shape: one row per seed, n_iter + 1 columns
    assert histories.shape == (3, 51), f"expected (3, 51), got {histories.shape}"

    # Row 0 matches a fresh run with seed=1
    swarm = Swarm(f, seed=1)
    swarm.run(50)
    assert np.allclose(histories[0], swarm.history), "row 0 does not match Swarm(seed=1) history"

def test_summarize():
    histories = np.array([[5, 2, 1],
                          [4, 4, 0.00003],
                          [9, 3, 3]])
    result = summarize(histories, 0)

    # The result is a dictionary with exactly the four expected keys
    assert isinstance(result, dict)
    assert set(result.keys()) == {"mean", "median", "std", "success"}

    # Each value matches the worked example
    assert np.isclose(result["mean"], 1.33334)
    assert np.isclose(result["median"], 1.0)
    assert np.isclose(result["std"], 1.2472, atol=1e-4)
    assert np.isclose(result["success"], 1 / 3)