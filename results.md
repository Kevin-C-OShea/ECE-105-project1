# Part 4: does a falling inertia weight help?

Your name: Kevin O'Shea 

## The results

Paste the table that `python compare.py` prints:

function    swarm                       mean      median         std   success
Sphere      Swarm                  6.072e-10   2.822e-10   9.109e-10      1.00
Sphere      LinearInertiaSwarm     3.539e-14   5.386e-15   5.201e-14      1.00
Rosenbrock  Swarm                      23.77       5.653       66.06      0.00
Rosenbrock  LinearInertiaSwarm         8.329       5.935       12.17      0.00
Rastrigin   Swarm                      7.242       6.965       3.208      0.00
Rastrigin   LinearInertiaSwarm         8.115       6.965       3.337      0.00
Ackley      Swarm                   0.000225   0.0001696   0.0001527      0.15
Ackley      LinearInertiaSwarm       0.08232   1.709e-06      0.3588      0.95

The convergence of both swarms on the four functions:

![Convergence of Swarm and LinearInertiaSwarm](compare.png)



## Discussion (200 to 300 words)

Your interpretation of your numbers, in your own words: an AI tool may criticize your draft, but it
may not write it. Answer these questions:

1. On which functions does `LinearInertiaSwarm` end closer to the minimum than `Swarm`? On which is
   it no better, or worse?
2. Do the mean, the median, and the success rate tell the same story? Where they disagree, find the
   runs that cause it (look at the final gaps, seed by seed), and say which number you trust and why.
3. In the plot, when does each swarm make most of its progress? Connect that to the inertia weight:
   0.729 at every step for `Swarm`, and 0.9 falling to 0.4 for `LinearInertiaSwarm`.
4. Is 20 runs enough to be sure? What experiment would make you more confident?

A mixed or negative result, reported honestly and explained, earns full credit.

The only functions which had a significantly better performance given the linearinertiaswarm were the sphere and Ackley functions. While both swarms successfully reached the minimum across all the trials, the linearinertiaswarm consistently converged closer to the minimum producing the lower mean and median gaps. On the other hand, the rastrigin function had a better mean performance given the standard swarm. 
 
The mean, median, and success rates do not tell the same story. Looking at the Ackley data suggests most of its runs finished near the minimum, but there are a few runs with poor results, meaning the swarm did not converge. This in turn skewed the results as seen below.  
 
Ackley Swarm 0.000225 0.0001696 0.0001527 0.15 
Ackley LinearInertiaSwarm 0.08232 1.709e-06 0.3588 0.95 

Pulling data from my Gaps.py comparison gives a more accurate representation. In the linearinertiaswarm seed 8 has an exponent of 0 were the rest have an exponent of -4 or less meaning the seed 8 gap is pulling the data.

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
 
The convergence plots show the standard swarms make most of their progress during the early stages of optimization. In comparison, the Linearinertiaswarm showed faster convergence during the late stages of the sphere and Ackley functions. The fast late-stage convergence is attributed to the change of inertial weights from 0.9 to 0.4, resulting in a refined optimization. The high inertial weight of (0.9) allows for the swarm to explore a greater area while the lower weight of (0.4) restricts the swarm. In comparison, the standard swarm has a constant interial wieght of 0.729 across all trials. 
 
While twenty runs established a solid baseline for compare.py and this experiment, more runs would be needed to claim that one swarm performs better. Twenty runs is not a sufficient sample size as it is only a small number of trials. For me to confidently state one of the swarms performs better, I’d start by increasing the number of runs from 20 to 100 or 200. This by default means the number of seeds would increase, and increasing the number of runs will provide more randomized starting conditions and a better representation of the typical performance. Finally, id compare the mean, median, and success rate across the larger sample to assess if the data remain consisted across both trials.  