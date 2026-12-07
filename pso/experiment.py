"""Experiments: many runs of a swarm, and a summary of how they ended.

A swarm is random: one run is one sample. To compare two kinds of swarm,
run each of them many times, with different seeds, and compare the results.
"""
import numpy as np


def run_trials(swarm_class, f, seeds, n_iter):
    """Part 4. Run one swarm per seed; return their histories, one row each.
    swarm_class: Swarm, or a subclass of it such as LinearInertiaSwarm.
        A class can be passed to a function like any other value, as
        champion(f, n_max) took a function in Lab 5. Each run is
        swarm_class(f, seed=seed), then .run(n_iter).
    f: the Objective to minimize
    seeds: the seeds, one per run, such as range(20)
    n_iter: the number of steps in each run
    Returns a NumPy array of shape (len(seeds), n_iter + 1): its row k is the
    history of the run with seed seeds[k], the best value at t = 0..n_iter.
    Example: run_trials(Swarm, Sphere(2), [1, 2, 3], 50) has shape (3, 51),
    and its row 0 is the history of Swarm(Sphere(2), seed=1) after .run(50).
    """
    histories = []
    for seed in seeds:
        swarm = swarm_class(f, seed=seed)
        swarm.run(n_iter)
        histories.append(swarm.history)
    return np.array(histories)



def summarize(histories, f_min, tol=1e-4):
    """Part 4. How the runs ended. The gap of a run is its final best value
    (the last column of histories) minus f_min, the true minimum.
    Returns a dictionary with four entries, each a Python float:
        "mean", "median", "std": of the gaps (std as np.std computes it)
        "success": the fraction of runs whose gap is less than tol
    Example: for histories [[5, 2, 1], [4, 4, 0.00003], [9, 3, 3]] and
    f_min = 0, the gaps are 1, 0.00003, and 3: the mean is 1.33334, the
    median 1.0, the std 1.2472..., and the success 1/3 (one gap below 0.0001).
    """
    histories = np.asarray(histories)
    gaps = histories[:, -1] - f_min
    return {
        "mean": float(np.mean(gaps)),
        "median": float(np.median(gaps)),
        "std": float(np.std(gaps)),
        "success": float(np.mean(gaps < tol)),
    }

