# Answers: Part 1 (reading the code) and Part 2's broken-on-purpose test

Your name: Kevin O'Shea

Answer below each question, in your own words. Where a question asks you to quote code, copy the
line(s) from the file and give the file and line number, like `pso/swarm.py:60`. You may use an AI
tool to help you read the code (log it in `ai_log.md`), but check every claim against the code, and
run the code to check it.

## 1.1 The update rule (4 points)

In `Swarm.step`, the new velocity is the sum of three terms: **inertia** (keep moving), **cognitive**
(toward the particle's own best position), and **social** (toward the swarm's best position). Quote
the code for each term. What are the default values of `w`, `c1`, and `c2`? For `Rastrigin(dim=2)`,
what is `v_max`, and what does it limit?
The three veocity terms 

Inertia Line 55-58 of swarm.py
    def inertia(self):
        """The inertia weight for the next step. Here it is always w; a
        subclass can replace this method to change w as the search goes on."""
        return self.w

Cognititve lines 65 and 66 of swarm.py
            self.V = (self.inertia() * self.V
                  + self.c1 * r1 * (self.P - self.X)

Social lines 65 and 67 of swarm.py
        self.V = (self.inertia() * self.V   
        + self.c2 * r2 * (p_g - self.X))

The defualt values of w, c1, adn c2 are passed in. set in the swarm constructor. 
w: 0.729
c1: 1.49445
c2: 1.49445

V_max for Rastrigin(dim=2)
Line 37 of swarm.py
self.v_max = 0.2 * (f.upper - f.lower) 
v_max = 0.2(5.12-(-5.12)) = 2.048

This value is preventing the particle from moving to far in one direction. Vmax is the maximum velocity in each cordinate dimenssion. 


## 1.2 Shapes and broadcasting (4 points)

For `swarm = Swarm(Rastrigin(dim=5), n_particles=30)`, give the shape of each of these inside `step`:
`self.X`, `self.V`, `r1`, `self.P`, `self.p_val`, `p_g`, `p_g - self.X`, `values`, `better`, and
`self.P[better]` (for the last one, say what its shape depends on). Then explain how `p_g - self.X`
works, though the two arrays have different shapes. Check your shapes by printing them.

Variable        Shape 
self.x          (30,5)
self.v          (30,5)
r1              (30,5)
self.p          (30,5)
self.p_val      (30,)
p_g             (30,5)
p_g-sel.x       (30,5)
values          (30,)
better          (30,)
self.p[better]  (22,5)

The issue with p_g -self.x is that the arrays have two diffrent sizes.
Numpy uses boradcasting to apply the 5 element vector to every row of self.x. 

Check of values through print statement. Added and removed print block in swarm.py, added a test to print. 

self.X:         (30, 5)
self.V:         (30, 5)
r1:             (30, 5)
self.P:         (30, 5)
self.p_val:     (30,)
p_g:            (5,)
p_g - self.X:   (30, 5)
values:         (30,)
better:         (30,)
self.P[better]: (22, 5)

## 1.3 Classes (4 points)

(a) `f = Booth()` runs which `__init__` method(s), in what order? Which line sets `f.lower`?

Booth is going to inherit behavior from objective, by creating both it calls the booth constructor first.
__init__ is not defined in booth so it is be inherited from objective.init() lines 25-30 functions.py only 27 for lower, self.lower = lower

    def __init__(self, dim, lower, upper, x_min, f_min):
        self.dim = dim
        self.lower = lower
        self.upper = upper
        self.x_min = np.array(x_min, dtype=float)
        self.f_min = f_min

(b) Which method runs for each of: `f(X)`, `len(swarm)`, `print(swarm)`?
Expression          Method
f(x)                objective.__call()      Lines 32-28 functions.py
len(swarm)          swamr.__len__()         Lines 47-49 swarm.py
 print(swarm)       swarm.__repr__()        Lines 51-53 swarm.py

(c) `__repr__` is written once, in `Objective`. Why does `repr(Booth())` give `Booth(dim=2)`, not
`Objective(dim=2)`?
This is an example of inheritance and polymorphism.  __repr__ uses   def __repr__(self): . The self. refers to an instamce of Booth

(d) `Booth` has no `__call__` method. Run `Booth()([1, 2, 3])`. What happens, and which line of code
makes it happen?
It raised a value error. This happened becuase the Bootj expects two cordinates but the input contains 3 

ValueError: Booth(dim=2) takes points with 2 coordinates, not 3

Lines 35-37 of functions.py

      if X.shape[1] != self.dim:
            raise ValueError(f"{self!r} takes points with {self.dim} coordinates, "
                             f"not {X.shape[1]}")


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

Without .copy()
[ 0.95623059 -0.00644236] 1.2983885711893564
[0.00475147 0.00495285] 1.2983885711893564

With .copy()
[ 0.95623059 -0.00644236] 1.2983885711893564
[ 0.95623059 -0.00644236] 1.2983885711893564

What changed:
The x coordinate updated as the swarm contunied through each itteration

What did not change:
VALUE did not change throught both trials 

Is the second print still true:
No the new coordinates are associated with a diffrent object vale. the printed value belongs to the orginial cordinates.


(b) An AI tool may tell you that the `.copy()` in `self.P = self.X.copy()` (in `__init__`) is needed,
or else the personal bests would move with the particles. Delete that `.copy()`, then run `pytest`
and `run_demo.py`. Does anything change? Explain why. (Hint: does `step` change the array `self.X` in
place, or make a new array?) Put `.copy()` back.

Step is making a new array and assigning self.x, It is not modifying the orrginal array in place. when the .copy() is removed self .x is assigned a new array but self.p is still pointing to the original untouched array.

## 1.5 Who calls whom (3 points)

Ask an AI tool for the call graph of one run of `run_demo.py`: which functions and methods call which
(including the dunder methods, and the methods of `Objective` and its subclasses). Paste its answer
here, exactly as it gave it. Then check every edge in the code. List the edges it got right, the ones
it missed, and the ones it made up, each with the line of code that shows it.

Call graph generated by CHAT-GPT

run_demo.py
│
├── Rastrigin(dim=2)
│   └── Rastrigin.__init__()
│       └── Objective.__init__()
│           └── np.zeros()
│
├── Swarm(f, n_particles=30, seed=105)
│   └── Swarm.__init__()
│       ├── np.random.default_rng()
│       ├── rng.uniform() [positions]
│       ├── rng.uniform() [velocities]
│       ├── Objective.__call__()
│       │   ├── np.array()
│       │   ├── np.atleast_2d()
│       │   └── Rastrigin.value()
│       │       ├── np.sum()
│       │       └── np.cos()
│       ├── np.argmin()
│       └── Swarm.best_value()
│
├── plt.subplots()
│
├── For each iteration:
│   ├── Swarm.run()
│   │   └── Swarm.step() [repeated]
│   │       ├── rng.random() [r1]
│   │       ├── rng.random() [r2]
│   │       ├── Swarm.inertia()
│   │       ├── np.clip() [velocity]
│   │       ├── np.clip() [position]
│   │       ├── Objective.__call__()
│   │       │   └── Rastrigin.value()
│   │       │       ├── np.sum()
│   │       │       └── np.cos()
│   │       ├── np.argmin()
│   │       └── Swarm.best_value()
│   │
│   ├── print(swarm)
│   │   └── Swarm.__repr__()
│   │       ├── Swarm.__len__()
│   │       ├── Swarm.best_value()
│   │       └── Objective.__repr__()
│   │
│   ├── plot_function()
│   │   ├── np.linspace()
│   │   ├── np.meshgrid()
│   │   ├── np.column_stack()
│   │   ├── Objective.__call__()
│   │   │   └── Rastrigin.value()
│   │   ├── ax.contourf()
│   │   └── ax.set_aspect()
│   │
│   └── plot_swarm()
│       ├── ax.plot()
│       ├── Swarm.best()
│       │   ├── np.ndarray.copy()
│       │   └── Swarm.best_value()
│       ├── ax.plot()
│       └── ax.set_title()
│
├── Swarm.best()
│   └── Swarm.best_value()
│
├── print(best position and value)
│
├── fig.suptitle()
│   └── Swarm.__repr__()
│       ├── Swarm.__len__()
│       └── Swarm.best_value()
│
├── fig.savefig()
└── plt.show()

Which ones did it get wright:
Rastrigin.__init__ → Objective.__init__	            functions.py:80
Swarm.__init__ → np.random.default_rng	            swarm.py:300
Swarm.__init__ → rng.uniform	                    swarm.py:303–304
Swarm.__init__ → Objective.__call__	                swarm.py:306
Objective.__call__ → Rastrigin.value	            functions.py:38, 
Swarm.__init__ → np.argmin	                        swarm.py:307
Swarm.__init__ → Swarm.best_value	                swarm.py:309
Swarm.run → Swarm.step	                            swarm.py:344–346
Swarm.step → Swarm.inertia	                        swarm.py:329
Swarm.step → np.clip	                            swarm.py:332–333
Swarm.step → Objective.__call__	                    swarm.py:334
Swarm.step → np.argmin	                            swarm.py:338
Swarm.step → Swarm.best_value	                    swarm.py:345–346 
print(swarm) → Swarm.__repr__	run_demo.py:18,     swarm.py:51–53
Swarm.__repr__ → Swarm.__len__	swarm.py:52,        swarm.py:47–49
Swarm.__repr__ → Swarm.best_value	                swarm.py:53
Swarm.__repr__ → Objective.__repr__	                swarm.py:52, functions.py:45–47
plot_function → Objective.__call__	                plots.py:234
plot_function → ax.contourf	                        plots.py:235
plot_function → ax.set_aspect	                    plots.py:236
plot_swarm → Swarm.best	                            plots.py:244
Swarm.best → Swarm.best_value	                    swarm.py:86
plot_swarm → ax.set_title	                        plots.py:246
fig.savefig	                                        run_demo.py:25
plt.show	                                        run_demo.py:26

Which ones did it get wrong: 
Objective.__call__ → np.array	                    functions.py:129
Objective.__call__ → np.atleast_2d	                functions.py:129
Swarm.step → rng.random (both calls)	            swarm.py:326–327
Swarm.step → np.argmin	                            swarm.py:338
plot_function → np.linspace	                        plots.py:231
plot_function → np.meshgrid                         plots.py:232
plot_function → np.column_stack	                    plots.py:233
plot_function → np.ndarray.ravel	                plots.py:233
plot_function → np.ndarray.reshape	                plots.py:234
plot_swarm → ax.plot (both calls)	                plots.py:242–245
fig.suptitle → Swarm.__repr__	run_demo.py:24,     swarm.py:51–53
Swarm.best → np.ndarray.copy	                    swarm.py:86

Which ones did it make up:

Claimed relationship
Swarm.__init__ → Rastrigin.value directly	

Why it is incorrect
The constructor calls f(self.X) at swarm.py:306. This invokes Objective.__call__, which then dispatches to Rastrigin.value at functions.py:38 and functions.py:82–83. It is an indirect call, not a direct call from the constructor.

Similarly, Swarm.step does not directly call Rastrigin.value. It calls self.f(self.X) at swarm.py:334, which invokes the inherited Objective.__call__ method and then the subclass's value method.


## 1.6 When the AI was wrong (2 points)

Describe one place in Part 1 where an AI answer was wrong, vague, or misleading, and how you found
out. If you never caught it out, say so, quote the answer you checked most carefully, and say how you
checked it.

In part 1.5 the call graph I had generated was missleading. I figured this out by running a test were I re-promted the tool to go back and check for any claims or paths it made up and it did come back with one. This shows it is important to verify the generated claim against source code rather then relying on the answer alone. 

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