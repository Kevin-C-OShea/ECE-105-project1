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

## Entry 6 

-My prompt 

I need to write a test block to print all the seeds along with their final gaps for Swarm and Linearinertiaswarm. I need this to compare which runs are pulling the mean and median sort the values in largest to smallest in this case that corelates to least to best performance. print each seed alongside its corresponding final gap. make it an easy to compare output with results in seprate columns.

-Its answer:

import numpy as np
from pso import Swarm, LinearInertiaSwarm, Ackley, run_trials

SEEDS = range(20)
N_ITER = 200
DIM = 10
F_MIN = 0.0


def final_gaps(swarm_class, f):
    """Return a list of (seed, final gap) pairs, sorted largest gap first."""
    histories = run_trials(swarm_class, f, SEEDS, N_ITER)
    gaps = histories[:, -1] - F_MIN
    pairs = list(zip(SEEDS, gaps))
    return sorted(pairs, key=lambda p: p[1], reverse=True)


f = Ackley(DIM)
swarm_rows = final_gaps(Swarm, f)
linear_rows = final_gaps(LinearInertiaSwarm, f)

print(f"Final gaps on {type(f).__name__}, sorted worst to best\n")
print(f"{'rank':<6}{'Swarm':^24}{'LinearInertiaSwarm':^28}")
print(f"{'':<6}{'seed':>6}{'gap':>16}{'seed':>8}{'gap':>16}")
print("-" * 54)

for rank, ((s_seed, s_gap), (l_seed, l_gap)) in enumerate(
        zip(swarm_rows, linear_rows), start=1):
    print(f"{rank:<6}{s_seed:>6}{s_gap:>16.4e}{l_seed:>8}{l_gap:>16.4e}")

print("-" * 54)
for name, rows in [("Swarm", swarm_rows), ("LinearInertiaSwarm", linear_rows)]:
    g = np.array([gap for _, gap in rows])
    print(f"{name:<20} mean={g.mean():.4e}  median={np.median(g):.4e}")

- What I accepted, changed, or rejected, and why; how I checked it:
I rejected this as it only tests ackley, i want to see all functions 

## Entry 7

-My prompt 
This block looks good over all except it is only testing the ackley function. Modify it so it tests all functions, i want to be able to compare data from all functions. 

-Its answer 
import numpy as np
from pso import (Swarm, LinearInertiaSwarm, Sphere, Rosenbrock, Rastrigin,
                 Ackley, run_trials)

SEEDS = range(20)
N_ITER = 200
DIM = 10
F_MIN = 0.0

functions = [Sphere(DIM), Rosenbrock(DIM), Rastrigin(DIM), Ackley(DIM)]


def final_gaps(swarm_class, f):
    """Return a list of (seed, final gap) pairs, sorted largest gap first."""
    histories = run_trials(swarm_class, f, SEEDS, N_ITER)
    gaps = histories[:, -1] - F_MIN
    pairs = list(zip(SEEDS, gaps))
    return sorted(pairs, key=lambda p: p[1], reverse=True)


for f in functions:
    swarm_rows = final_gaps(Swarm, f)
    linear_rows = final_gaps(LinearInertiaSwarm, f)

    print(f"\n{'=' * 54}")
    print(f"{type(f).__name__}: final gaps, sorted worst to best")
    print('=' * 54)
    print(f"{'rank':<6}{'Swarm':^24}{'LinearInertiaSwarm':^28}")
    print(f"{'':<6}{'seed':>6}{'gap':>16}{'seed':>8}{'gap':>16}")
    print("-" * 54)

    for rank, ((s_seed, s_gap), (l_seed, l_gap)) in enumerate(
            zip(swarm_rows, linear_rows), start=1):
        print(f"{rank:<6}{s_seed:>6}{s_gap:>16.4e}{l_seed:>8}{l_gap:>16.4e}")

    print("-" * 54)
    for name, rows in [("Swarm", swarm_rows),
                       ("LinearInertiaSwarm", linear_rows)]:
        g = np.array([gap for _, gap in rows])
        print(f"{name:<20} mean={g.mean():.4e}  median={np.median(g):.4e}")

- What I accepted, changed, or rejected, and why; how I checked it:
Before accepting this I checked to make sure it tested all the fucntions. In addtions i made sure it ran both swarm types, how it extracted the final gaps, and how it sorts the data. I accepted the block after reviewing how the data was presented 

results 
======================================================
Sphere: final gaps, sorted worst to best
======================================================
rank           Swarm               LinearInertiaSwarm     
        seed             gap    seed             gap
------------------------------------------------------
1          1      4.3207e-09      13      1.9831e-13
2          5      1.0762e-09       8      1.0881e-13
3          8      9.4926e-10      18      1.0505e-13
4          6      8.3667e-10      16      9.0926e-14
5         14      8.3574e-10      17      6.0758e-14
6         11      7.9761e-10      10      6.0485e-14
7         12      6.3056e-10       0      2.7977e-14
8          4      5.1508e-10       3      1.9449e-14
9          7      4.6575e-10      14      7.5223e-15
10         0      3.2004e-10      15      6.0611e-15
11        16      2.4437e-10       2      4.7104e-15
12         2      1.9921e-10       4      4.2599e-15
13        17      1.5444e-10      19      4.0916e-15
14         9      1.5400e-10       1      2.8665e-15
15        18      1.5205e-10       5      1.9925e-15
16        13      1.3226e-10       6      1.3185e-15
17        10      1.3035e-10       9      1.0015e-15
18        19      1.1712e-10      12      8.7750e-16
19         3      6.7424e-11      11      6.7490e-16
20        15      4.5371e-11       7      6.0280e-16
------------------------------------------------------
Swarm                mean=6.0721e-10  median=2.8220e-10
LinearInertiaSwarm   mean=3.5387e-14  median=5.3858e-15

======================================================
Rosenbrock: final gaps, sorted worst to best
======================================================
rank           Swarm               LinearInertiaSwarm     
        seed             gap    seed             gap
------------------------------------------------------
1          8      3.0451e+02       6      6.0647e+01
2         12      7.2230e+01      16      9.5923e+00
3          6      9.3303e+00      11      7.8871e+00
4         16      9.0592e+00       0      7.6196e+00
5         11      7.4992e+00       7      6.6157e+00
6          7      7.1079e+00      14      6.3482e+00
7          5      7.1044e+00       9      6.1767e+00
8         13      6.2999e+00       4      6.0979e+00
9         19      6.2035e+00       5      6.0086e+00
10        18      5.6655e+00      18      5.9850e+00
11        17      5.6406e+00      10      5.8847e+00
12         4      5.6296e+00      17      5.7594e+00
13         3      5.4143e+00       3      5.6382e+00
14        15      5.3543e+00       1      5.4249e+00
15         1      4.6997e+00       8      5.1622e+00
16        10      4.6967e+00       2      5.1201e+00
17         0      3.3883e+00      19      4.9444e+00
18         2      2.7174e+00      15      4.8202e+00
19         9      2.7148e+00      13      8.3976e-01
20        14      9.0349e-02      12      9.2665e-03
------------------------------------------------------
Swarm                mean=2.3768e+01  median=5.6531e+00
LinearInertiaSwarm   mean=8.3290e+00  median=5.9349e+00

======================================================
Rastrigin: final gaps, sorted worst to best
======================================================
rank           Swarm               LinearInertiaSwarm     
        seed             gap    seed             gap
------------------------------------------------------
1          6      1.3933e+01      17      1.6915e+01
2          3      1.2940e+01       9      1.1940e+01
3          0      1.2105e+01      14      1.1939e+01
4          1      9.9858e+00      11      1.1939e+01
5         19      9.9496e+00      10      1.0945e+01
6         16      8.2665e+00       5      1.0067e+01
7          7      7.9598e+00       1      8.9547e+00
8         14      7.9597e+00       4      8.9546e+00
9          8      6.9694e+00       2      7.9597e+00
10        10      6.9657e+00      16      6.9654e+00
11        17      6.9648e+00      12      6.9649e+00
12         5      6.9648e+00      13      6.9647e+00
13        15      5.9924e+00      15      6.9647e+00
14         2      5.9704e+00      19      5.9698e+00
15        12      4.9858e+00       6      5.9698e+00
16        13      4.9748e+00       7      5.9698e+00
17         4      3.9798e+00       3      5.9698e+00
18         9      2.9971e+00       0      4.9749e+00
19        18      2.9915e+00      18      3.9798e+00
20        11      1.9929e+00       8      1.9899e+00
------------------------------------------------------
Swarm                mean=7.2425e+00  median=6.9652e+00
LinearInertiaSwarm   mean=8.1149e+00  median=6.9651e+00

======================================================
Ackley: final gaps, sorted worst to best
======================================================
rank           Swarm               LinearInertiaSwarm     
        seed             gap    seed             gap
------------------------------------------------------
1          1      6.5062e-04       8      1.6462e+00
2          2      5.9367e-04       2      3.2793e-05
3         18      3.1526e-04      15      1.8790e-05
4          6      3.0521e-04      13      1.2712e-05
5          0      2.9689e-04      10      7.3896e-06
6         13      2.8581e-04       7      6.2743e-06
7         17      2.6655e-04       5      3.5208e-06
8         19      2.4244e-04       1      2.6498e-06
9          3      1.7616e-04       4      1.9375e-06
10        12      1.7248e-04      11      1.8947e-06
11        14      1.6666e-04      18      1.5229e-06
12         8      1.5256e-04      16      1.4536e-06
13         9      1.4183e-04       0      1.2876e-06
14        11      1.3533e-04       3      1.0739e-06
15         5      1.1747e-04      14      7.6733e-07
16         7      1.1179e-04      12      6.6053e-07
17        10      1.0529e-04      17      5.1095e-07
18         4      9.7503e-05      19      4.6303e-07
19        16      9.1516e-05       6      3.1589e-07
20        15      7.5236e-05       9      1.4930e-07
------------------------------------------------------
Swarm                mean=2.2501e-04  median=1.6957e-04
LinearInertiaSwarm   mean=8.2316e-02  median=1.7088e-06