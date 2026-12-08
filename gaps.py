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