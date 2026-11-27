"""Watch a swarm search: 30 particles look for the minimum of the
two-dimensional Rastrigin function, at (0, 0), among its many bumps.

Run it from the project folder (the one that holds pso/):
    python run_demo.py
It prints the swarm at four steps, and saves the picture as demo.png.
"""
import matplotlib.pyplot as plt
from pso import Swarm, Rastrigin
from pso.plots import plot_function, plot_swarm

f = Rastrigin(dim=2)
swarm = Swarm(f, n_particles=30, seed=105)

fig, axes = plt.subplots(1, 4, figsize=(14, 3.9))
for ax, t in zip(axes, [0, 5, 20, 60]):
    swarm.run(t - swarm.t)              # step until the swarm has taken t steps
    print(swarm)
    plot_function(ax, f)
    plot_swarm(ax, swarm)

x, value = swarm.best()
print(f"best position: ({x[0]:.6f}, {x[1]:.6f}), value {value:.3g}")
fig.suptitle(f"{swarm!r}")
fig.savefig("demo.png", dpi=150, bbox_inches="tight")
plt.show()
