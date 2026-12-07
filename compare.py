"""Part 4: does a falling inertia weight help? Compare Swarm with
LinearInertiaSwarm on four test functions in 10 dimensions, 20 runs each.

Run it from the project folder:
    python compare.py
It prints a table, one row per function and swarm, and saves compare.png:
one panel per function, with both swarms' convergence on it.
"""
import matplotlib.pyplot as plt
from pso import Swarm, Sphere, Rastrigin, Rosenbrock, Ackley, LinearInertiaSwarm, run_trials, summarize
from pso.plots import plot_convergence

SEEDS = range(20)       # 20 runs per swarm per function
N_ITER = 200            # steps per run (LinearInertiaSwarm's t_max is 200 too)
DIM = 10                # coordinates per point
F_MIN = 0.0             # the true minimum of all four functions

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

        plot_convergence(ax, histories, F_MIN, label=swarm_class.__name__)

    ax.set_title(type(f).__name__)
    ax.legend()

fig.tight_layout()
fig.savefig("compare.png")