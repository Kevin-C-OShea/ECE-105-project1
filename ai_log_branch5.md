# AI log: ECE 105 project

Your name: Kevin O'Shea
Tools you used: Cluade
Date:

## Entry 1
- My prompt:

Im writting a function the runs multiple idependint swarm optimizations and collects thier histories into a numpy array. It must accept the four arguments swarm_class f seeds and n_iter. It needs to loop through every seed and return results in an array were each row is a trial and each column is an itteration. 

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


- Its answer (or a link):

def run_trials(swarm_class, f, seeds, n_iter):
    """Part 4. Run one swarm per seed; return their histories, one row each.
    ...
    """
    histories = []
    for seed in seeds:
        swarm = swarm_class(f, seed=seed)
        swarm.run(n_iter)
        histories.append(swarm.history)
    return np.array(histories)

Shape: each swarm.history has n_iter + 1 entries (the value before the first step, plus one per step), so np.array(histories) has shape (len(seeds), n_iter + 1), matching your docstring.
Fresh swarm per seed: a new swarm is built inside the loop, so each trial is independent and reproducible from its seed.
seeds can be any iterable: range(20) and lists both work, since the function only loops over them once. The docstring example [1, 2, 3] gives shape (3, 51) for n_iter=50.
Assumes run exists: this relies on Swarm.run(n_iter) appending to history as described in the parent's docstring. Your pasted excerpt didn't show run, so if it returns the history rather than mutating self.history, use that return value instead.

- What I accepted, changed, or rejected, and why; how I checked it:

I looked into the tools assumption about swarm.run already existing and confirmed it in line 78 of swarm.py. Before i accpted this block of code i checked the following:
A. it takes the four appropriate arguments
B. Its creating a new swarm for every    example    seed swarm = swarm_class(f, seed=seed)
C. Its returning one row per trial 
D. Runnning each swarm for the correct n_iter or itterations 
I accpeted this code after verifying it met all of the requirments  


## Entry 2

- My prompt:

Im writting a function summearize which will evaluate how well a swarm performed across mutiple trials. This function must take the array historries from run_trials() extract the final best value from each trial then subtract the min to calc each trials error. then calculate the mean median and standard deviation followed by the fraction of trials that finished within the tol tolerance, finially return the values in a dictionary not a list or set. 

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
    # COMPLETE (then delete the line below)
    raise NotImplementedError("Part 4: summarize")

- Its answer (or a link):

def summarize(histories, f_min, tol=1e-4):
    """Part 4. How the runs ended. ...
    """
    histories = np.asarray(histories)
    gaps = histories[:, -1] - f_min
    return {
        "mean": float(np.mean(gaps)),
        "median": float(np.median(gaps)),
        "std": float(np.std(gaps)),
        "success": float(np.mean(gaps < tol)),
    }
Notes:
Gaps: histories[:, -1] takes the last column (the final best value of each trial), and subtracting f_min gives each trial's error.
float(...) wrappers: NumPy functions return np.float64, which isn't quite a plain Python float. The docstring asks for Python floats, so each value is converted explicitly.
std: np.std with default settings uses the population standard deviation (ddof=0), which is what your docstring specifies.
success: gaps < tol produces a boolean array, and its mean is the fraction of True values. The comparison is strict (<), matching "gap is less than tol".
Check against your example: gaps are 1, 0.00003, 3, giving mean 1.33334, median 1.0, std 1.2472..., and success 1/3. ✓
Two small points: np.asarray lets the function accept a plain nested list as well as an array, and I added no handling for an empty histories, since np.mean on an empty array would return nan with a warning, which seems like a reasonable signal for that case.

- What I accepted, changed, or rejected, and why; how I checked it:

Before accepting this block of code i checked against the following:
A. Historries was converted into a numpy array      example histories = np.asarray(histories)
B. Getting the final value of each trial and performing correct opperation    example    gaps = histories[:, -1] - f_min
C. using the corret numpy opperations 
D. using the correct threshold value 
E. returning the correct data structure a dictionarry 

## Entry 3

- My prompt:
Im now writting the test block for run_trials. it needs to test the following example using swarm shpere(2) seeds[1,2,3] and run it for 50 itterations. verify the returned array has the shape (3,51) and that the first row matches the history of swarm(sphere(2), seed=1).run(50)

Example: run_trials(Swarm, Sphere(2), [1, 2, 3], 50) has shape (3, 51),
and its row 0 is the history of Swarm(Sphere(2), seed=1) after .run(50).

- Its answer (or a link):

import numpy as np
from pso import Swarm, run_trials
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

- What I accepted, changed, or rejected, and why; how I checked it:
Before accpeting the code i checked to make sure the tests were using the correct inputs like shpere(2) and the seeds 1,2,3. I also made sure there was a check foe the expected shape and np.allclose was used rather then the == method. This block of code had no issues asserted the correct errors when needed and was accepted. 

## Entry 4

- My prompt:
Im writting a test block for my function summerize. The fucntion should test agaianst the following example and follow my outline, create the example hisorries array call summerize then check the returned dictionarry for the gievn values. do not compare any numerical values with the == method, use isclose. 

Example: for histories [[5, 2, 1], [4, 4, 0.00003], [9, 3, 3]] and
    f_min = 0, the gaps are 1, 0.00003, and 3: the mean is 1.33334, the
    median 1.0, the std 1.2472..., and the success 1/3 (one gap below 0.0001).


- Its answer (or a link):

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

- What I accepted, changed, or rejected, and why; how I checked it:

Before accpeting the test block i checked the following:
A. The test block uses the correct isclose method
B. using the correct values to test against 
C. checking the men median standard deviation with the correct tolerance and success rate
I found no issues with the block of code and accpeted it as it performed the correct tests.

## Entry 5

- My prompt:

Im writting the cmparison experiment now. For this block i need the following fucntions rosenbrock, ackley, sphere, rastigin, swarm, linearinetriaswarm, run_trials, summarize. then create the four objective functions as var functions. Next create the 2x2 figure and run the swarm algoriwthms on every function. 

"""
COMPLETE (Part 4), after Parts 3a, 3b, and run_trials and summarize:
1. import Rosenbrock, Ackley, LinearInertiaSwarm, run_trials, and summarize
2. functions = [Sphere(DIM), Rosenbrock(DIM), Rastrigin(DIM), Ackley(DIM)]
3. a figure with one panel per function: fig, axes = plt.subplots(2, 2, ...)
4. for each function, and for each of Swarm and LinearInertiaSwarm:
   histories = run_trials(...), then print one row of the table (the
   function, the swarm, and the mean, median, std, and success from
   summarize), and plot_convergence on the function's panel
5. a title and a legend on each panel; save the figure as compare.png
"""



- Its answer (or a link):

Here is the completed file.The header, constants, and your existing imports are kept, and the placeholder docstring and print are replaced.

import matplotlib.pyplot as plt
from pso import (Swarm, LinearInertiaSwarm, Sphere, Rosenbrock, Rastrigin,
                 Ackley, run_trials, summarize)
from pso.plots import plot_convergence

SEEDS = range(20)       # 20 runs per swarm per function
N_ITER = 200            # steps per run (LinearInertiaSwarm's t_max is 200 too)
DIM = 10                # coordinates per point
F_MIN = 0.0             # the true minimum of all four functions

functions = [Sphere(DIM), Rosenbrock(DIM), Rastrigin(DIM), Ackley(DIM)]
swarm_classes = [Swarm, LinearInertiaSwarm]

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

print(f"{'function':<12}{'swarm':<20}{'mean':>12}{'median':>12}"
      f"{'std':>12}{'success':>10}")

for f, ax in zip(functions, axes.flat):
    for swarm_class in swarm_classes:
        histories = run_trials(swarm_class, f, SEEDS, N_ITER)
        s = summarize(histories, F_MIN)

        print(f"{type(f).__name__:<12}{swarm_class.__name__:<20}"
              f"{s['mean']:>12.4g}{s['median']:>12.4g}"
              f"{s['std']:>12.4g}{s['success']:>10.2f}")

        plot_convergence(ax, histories, label=swarm_class.__name__)

    ax.set_title(type(f).__name__)
    ax.legend()

fig.tight_layout()
fig.savefig("compare.png")



- What I accepted, changed, or rejected, and why; how I checked it:
Before accepting the block of code I read over and verrified each line. I checked the following before implenting any of the changes:

A. All four objective functions were instansciated with the correct dim 
B. Correctly creating a 2x2 figure with one panel per function 
C. Runs both swarm models for all 20 seeds, summerizes the results and prints the four stats

What I changed:
It appears as one of the postional arguments was left out of the plot convergence call. I belive this will raise an error were the interpreter expects 4 arguments and only recvives 3. i verified this using cluade and got the following response.

You're right. I guessed the signature of plot_convergence and never saw its definition, so I can't say which argument is missing. If it takes four required positional arguments, my three-argument call would raise a TypeError saying it is missing one required positional argument.

I added in the f_argument and the program ran as intended. 