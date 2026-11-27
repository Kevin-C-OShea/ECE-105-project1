"""Pictures of a swarm and of its progress, with matplotlib.

Each function draws on an Axes, ax, that the caller made with
plt.subplots, so one figure can hold several pictures side by side.
"""
import numpy as np


def plot_function(ax, f, n=200):
    """Shade ax with the values of a two-dimensional Objective f over its box
    (darker is lower), from an n-by-n grid of points."""
    xs = np.linspace(f.lower, f.upper, n)
    XX, YY = np.meshgrid(xs, xs)                          # two (n, n) grids
    points = np.column_stack([XX.ravel(), YY.ravel()])    # (n*n, 2): a point per row
    Z = f(points).reshape(XX.shape)                       # back to (n, n)
    ax.contourf(XX, YY, Z, levels=30, cmap="viridis")
    ax.set_aspect("equal")


def plot_swarm(ax, swarm):
    """Draw the particles of a two-dimensional swarm (white dots) and the
    swarm's best position (a red star), titled with its step t."""
    ax.plot(swarm.X[:, 0], swarm.X[:, 1], "o", color="white", markersize=4,
            markeredgecolor="black", markeredgewidth=0.4)
    x, _ = swarm.best()
    ax.plot(x[0], x[1], "*", color="red", markersize=12, markeredgecolor="black")
    ax.set_title(f"t = {swarm.t}")


def plot_convergence(ax, histories, f_min, label):
    """Plot how far above the minimum a swarm is at each step, over many runs.
    histories: one row per run (as run_trials returns them). The line is the
    median over the runs of (best value - f_min); the shaded band holds the
    middle half of the runs (25th to 75th percentile). The y axis is log
    scale, which cannot show 0: gaps below 1e-16 are drawn at 1e-16."""
    gap = np.maximum(np.asarray(histories) - f_min, 1e-16)
    t = np.arange(gap.shape[1])
    low, middle, high = np.percentile(gap, [25, 50, 75], axis=0)
    line, = ax.plot(t, middle, label=label)
    ax.fill_between(t, low, high, color=line.get_color(), alpha=0.25)
    ax.set_yscale("log")
    ax.set_xlabel("step t")
    ax.set_ylabel("best value - minimum")
