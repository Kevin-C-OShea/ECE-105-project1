# AI log: ECE 105 project

Your name: Kevin O'Shea 

Tools you used ChatGPT 

## Entry 1

- My prompt:
I need a call grapgh of one run of my PSO project. Please identify which functions and themods are called including the dunder metods and the metods of Ojective and its subclasses. Then i want you to go back and check it for every function call relationship and check if its present, edge cases, and the edge cases you made up. 

- Its answer 
This has two parts: first, generate a call graph; second, act as a code reviewer and verify whether every function-call relationship is actually present.

I can help you do both, but I need the exact current source code to avoid inventing call relationships or line numbers.

From your project root, run this command:
for f in run_demo.py pso/*.py; do
    echo "\n========== $f =========="
    nl -ba "$f"
done

... pasted what it needed and got the following ...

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

2. Edges the AI got right
Rastrigin.__init__ → Objective.__init__	functions.py:80
Swarm.__init__ → np.random.default_rng	swarm.py:300
Swarm.__init__ → rng.uniform	swarm.py:303–304
Swarm.__init__ → Objective.__call__	swarm.py:306
Objective.__call__ → Rastrigin.value	functions.py:38, with the override at functions.py:82–83
Swarm.__init__ → np.argmin	swarm.py:307
Swarm.__init__ → Swarm.best_value	swarm.py:309
Swarm.run → Swarm.step	swarm.py:344–346
Swarm.step → Swarm.inertia	swarm.py:329
Swarm.step → np.clip	swarm.py:332–333
Swarm.step → Objective.__call__	swarm.py:334
Swarm.step → np.argmin	swarm.py:338
Swarm.step → Swarm.best_value	swarm.py:345–346 indirectly through step's history update at line 346
print(swarm) → Swarm.__repr__	run_demo.py:18, swarm.py:51–53
Swarm.__repr__ → Swarm.__len__	swarm.py:52, swarm.py:47–49
Swarm.__repr__ → Swarm.best_value	swarm.py:53
Swarm.__repr__ → Objective.__repr__	swarm.py:52, functions.py:45–47
plot_function → Objective.__call__	plots.py:234
plot_function → ax.contourf	plots.py:235
plot_function → ax.set_aspect	plots.py:236
plot_swarm → Swarm.best	plots.py:244
Swarm.best → Swarm.best_value	swarm.py:86
plot_swarm → ax.set_title	plots.py:246
fig.savefig	run_demo.py:25
plt.show	run_demo.py:26

3. Edges the AI missed
Objective.__call__ → np.array	functions.py:129
Objective.__call__ → np.atleast_2d	functions.py:129
Swarm.step → rng.random (both calls)	swarm.py:326–327
Swarm.step → np.argmin	swarm.py:338
plot_function → np.linspace	plots.py:231
plot_function → np.meshgrid	plots.py:232
plot_function → np.column_stack	plots.py:233
plot_function → np.ndarray.ravel	plots.py:233
plot_function → np.ndarray.reshape	plots.py:234
plot_swarm → ax.plot (both calls)	plots.py:242–245
fig.suptitle → Swarm.__repr__	run_demo.py:24, swarm.py:51–53
Swarm.best → np.ndarray.copy	swarm.py:86

4. Edges the AI made up
Swarm.__init__ → Rastrigin.value directly	
The constructor calls f(self.X) at swarm.py:306. This invokes Objective.__call__, which then dispatches to Rastrigin.value at functions.py:38 and functions.py:82–83. It is an indirect call, not a direct call from the constructor.

- What I accepted, changed, or rejected, and why; how I checked it:
I reviewed each of the accpetd, missed and made up cases and accepted them. I then went back and reviewed each call back to the corresponding lines ensuring the tool did not produce any inccorrect or unsupported calls. 