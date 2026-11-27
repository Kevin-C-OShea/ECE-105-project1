# ECE 105 project: a particle swarm optimizer

A particle swarm optimizer (PSO), written as a Python package, with tests. The project handout
(ProjectHandout.pdf, on Canvas) says what to do; this file says how the code is laid out and how to
run it.

## The layout

```
pso/                 the package: "import pso", or "from pso import Swarm"
    __init__.py      what "from pso import ..." finds
    functions.py     test functions: Objective and its subclasses (Part 3a adds two)
    swarm.py         Swarm, the optimizer
    variants.py      subclasses of Swarm (Part 3b)
    experiment.py    many runs, and their summary (Part 4)
    plots.py         pictures, with matplotlib
tests/               the tests: pytest runs every test_*.py file in here
run_demo.py          watch one swarm search: saves demo.png
compare.py           Part 4's experiment: saves compare.png
pyproject.toml       settings: tells pytest where the tests and the package are
answers.md           your answers to Part 1 (and Part 2's broken-on-purpose test)
results.md           your Part 4 results and discussion
ai_log.md            your log of every use of an AI tool
```

## Running it

In a terminal, in this folder (the one that holds `pso/`), with `conda activate ece105` first:

```
pytest               run all the tests (4 pass at the start)
python run_demo.py   one swarm on the Rastrigin function
python compare.py    Part 4's experiment (once you have written it)
```

Run them from this folder. From anywhere else, Python cannot find the package `pso`.
