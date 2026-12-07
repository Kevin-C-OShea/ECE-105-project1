"""pso: a particle swarm optimizer, as a package.

    from pso import Swarm, Booth
    swarm = Swarm(Booth(), seed=1)
    x, value = swarm.run(100)

The modules:
    functions.py   test functions: Objective and its subclasses
    swarm.py       Swarm, the optimizer
    variants.py    subclasses of Swarm (Part 3b)
    experiment.py  many runs, and their summary (Part 4)
    plots.py       pictures with matplotlib
"""
from pso.functions import Objective, Sphere, Booth, Rastrigin, Ackley, Rosenbrock
from pso.swarm import Swarm
from pso.variants import LinearInertiaSwarm
from pso.experiment import run_trials, summarize

# Part 3: also import Ackley and Rosenbrock (from pso.functions) and
#         LinearInertiaSwarm (from pso.variants), so that "from pso import ..." finds them
# Part 4: also import run_trials and summarize (from pso.experiment)
