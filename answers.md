# Answers: Part 1 (reading the code) and Part 2's broken-on-purpose test

Your name:

Answer below each question, in your own words. Where a question asks you to quote code, copy the
line(s) from the file and give the file and line number, like `pso/swarm.py:60`. You may use an AI
tool to help you read the code (log it in `ai_log.md`), but check every claim against the code, and
run the code to check it.

## 1.1 The update rule (4 points)

In `Swarm.step`, the new velocity is the sum of three terms: **inertia** (keep moving), **cognitive**
(toward the particle's own best position), and **social** (toward the swarm's best position). Quote
the code for each term. What are the default values of `w`, `c1`, and `c2`? For `Rastrigin(dim=2)`,
what is `v_max`, and what does it limit?

## 1.2 Shapes and broadcasting (4 points)

For `swarm = Swarm(Rastrigin(dim=5), n_particles=30)`, give the shape of each of these inside `step`:
`self.X`, `self.V`, `r1`, `self.P`, `self.p_val`, `p_g`, `p_g - self.X`, `values`, `better`, and
`self.P[better]` (for the last one, say what its shape depends on). Then explain how `p_g - self.X`
works, though the two arrays have different shapes. Check your shapes by printing them.

## 1.3 Classes (4 points)

(a) `f = Booth()` runs which `__init__` method(s), in what order? Which line sets `f.lower`?

(b) Which method runs for each of: `f(X)`, `len(swarm)`, `print(swarm)`?

(c) `__repr__` is written once, in `Objective`. Why does `repr(Booth())` give `Booth(dim=2)`, not
`Objective(dim=2)`?

(d) `Booth` has no `__call__` method. Run `Booth()([1, 2, 3])`. What happens, and which line of code
makes it happen?

## 1.4 Copies (3 points)

(a) In `Swarm.best`, delete `.copy()`. Then run:

```python
from pso import Swarm, Rastrigin
swarm = Swarm(Rastrigin(dim=2), seed=7)
x, value = swarm.run(10)
print(x, value)
swarm.run(40)
print(x, value)
```

What changes between the two prints, what does not, and why? Is the second print still true? Put
`.copy()` back.

(b) An AI tool may tell you that the `.copy()` in `self.P = self.X.copy()` (in `__init__`) is needed,
or else the personal bests would move with the particles. Delete that `.copy()`, then run `pytest`
and `run_demo.py`. Does anything change? Explain why. (Hint: does `step` change the array `self.X` in
place, or make a new array?) Put `.copy()` back.

## 1.5 Who calls whom (3 points)

Ask an AI tool for the call graph of one run of `run_demo.py`: which functions and methods call which
(including the dunder methods, and the methods of `Objective` and its subclasses). Paste its answer
here, exactly as it gave it. Then check every edge in the code. List the edges it got right, the ones
it missed, and the ones it made up, each with the line of code that shows it.

## 1.6 When the AI was wrong (2 points)

Describe one place in Part 1 where an AI answer was wrong, vague, or misleading, and how you found
out. If you never caught it out, say so, quote the answer you checked most carefully, and say how you
checked it.

## Part 2: a test that fails

Pick one of your Part 2 tests. Break the code on purpose (for example, remove the `np.clip` of the
positions in `step`), run `pytest`, and paste the failure here. Then undo the change. Which test
caught it, and what did its message tell you?

I Implemented two tests one in each modlue. One test checks the amount of dimensions passed to sphere and the other one checks to see if the orrginal minimum array is being modified. I was able to manipulate the test is valid input by changing line 35 in functions.py. Changing this intorduces the potential for a bug n the dimension calculation. 

=========================================== test session starts ===========================================
platform darwin -- Python 3.14.7, pytest-9.1.1, pluggy-1.6.0 -- /opt/anaconda3/envs/ece105/bin/python
cachedir: .pytest_cache
rootdir: /Users/kevinoshea/Desktop/ECE-105-project1/ECE-105-project1
configfile: pyproject.toml
collected 5 items                                                                                          

tests/test_functions.py::test_booth_by_hand PASSED                                                  [ 20%]
tests/test_functions.py::test_sphere_by_hand PASSED                                                 [ 40%]
tests/test_functions.py::test_known_min PASSED                                                      [ 60%]
tests/test_functions.py::test_one_per_row PASSED                                                    [ 80%]
tests/test_functions.py::test_invailid_input FAILED                                                 [100%]

================================================ FAILURES =================================================
___________________________________________ test_invailid_input ___________________________________________

    def test_invailid_input():
        f = Sphere(dim=3)
    
>       with pytest.raises(ValueError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE ValueError

tests/test_functions.py:40: Failed
========================================= short test summary info =========================================
FAILED tests/test_functions.py::test_invailid_input - Failed: DID NOT RAISE ValueError
======================================= 1 failed, 4 passed in 0.15s =======================================