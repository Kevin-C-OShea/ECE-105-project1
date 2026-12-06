# AI log: ECE 105 project

Your name: Kevin O'Shea 

Tools you used  ChatGPT 

## Entry 1 
My Prompt: if im testing a swarm on Rastrigin(3); and Shpere(2) wouldnt that imply i need to import those two classes from PSO

Answer given: Yes. If your test file uses both Rastrigin(3) and Sphere(2), you need to import both classes, along with Swarm.

Actions taken: Added the two classes to the top of file error surronding this issue went away



## Entry 2
- My prompt: My test i failing and it appears to be on the same speed test. i have attached the most recent output with the assert called out. i have two swarms seeded at the same value and im checking them for conscistency. 

rootdir: /Users/kevinoshea/Desktop/ECE-105-project1/ECE-105-project1
configfile: pyproject.toml
collected 6 items                                                                                         

tests/test_swarm.py::test_len_and_repr PASSED                                                       [ 16%]
tests/test_swarm.py::test_one_step PASSED                                                           [ 33%]
tests/test_swarm.py::test_in_bounds PASSED                                                          [ 50%]
tests/test_swarm.py::test_history PASSED                                                            [ 66%]
tests/test_swarm.py::test_same_speed FAILED                                                         [ 83%]
tests/test_swarm.py::test_sphere_min PASSED                                                         [100%]

================================================ FAILURES =================================================
_____________________________________________ test_same_speed _____________________________________________

    def test_same_speed():
        swarm1 = Swarm(Rastrigin(dim=3), seed=7)
        swarm2 = Swarm(Rastrigin(dim=3), seed=7)
        swarm3 = Swarm(Rastrigin(dim=3), seed=42)
    
        for _ in range(20):
            swarm1.step()
            swarm2.step()
            swarm3.step()
    
        assert np.array_equal(swarm1.history, swarm2.history)
>       assert np.array_equal(swarm1.history, swarm3.history)
E       assert False
E        +  where False = <function array_equal at 0x106dc0930>([26.891450488600164, 15.752027360155491, 15.730594042917362, 5.373544633959462, 5.373544633959462, 5.373544633959462, ...], [27.756733697644883, 11.746159120834413, 8.776104823816425, 7.12938460659548, 7.12938460659548, 7.12938460659548, ...])
E        +    where <function array_equal at 0x106dc0930> = np.array_equal
E        +    and   [26.891450488600164, 15.752027360155491, 15.730594042917362, 5.373544633959462, 5.373544633959462, 5.373544633959462, ...] = Swarm(Rastrigin(dim=3), n_particles=30, t=20, best=0.2719).history
E        +    and   [27.756733697644883, 11.746159120834413, 8.776104823816425, 7.12938460659548, 7.12938460659548, 7.12938460659548, ...] = Swarm(Rastrigin(dim=3), n_particles=30, t=20, best=4.021).history

tests/test_swarm.py:68: AssertionError
========================================= short test summary info =========================================
FAILED tests/test_swarm.py::test_same_speed - assert False
======================================= 1 failed, 5 passed in 0.12s =======================================
(ece105) kevinoshea@Mac ECE-105-project1 % 

What I accepted, changed, or rejected, and why; how I checked it:

1. Make sure you're creating two separate swarms with the same seed:
2. Check your Swarm.__init__
    Look for how you initialize your random number generator.
3.Check your step() method
    Make sure all random values are generated using the swarm's own generator:

What I Changed 

It didnt point me directly to the answer but forced me to review my own code were i found a mistake. In my second check i look to see if two diffrent seeds produce the same values, except i forgot the not. i added this back in and conformed it by running the tests. 

## Entry 3

-My Prompt Im designing a test for my PSO project. I want to detect if my function is working as intented, its supposed to take a copy of an array and update it based on a certain set of values only if it fits the parameters. I plan on checking the array copy against the orriginal and then set all the elements in the array to 999 and then check the orginal again to see if the change was applied to the copy or to the original. Is this a valid approach.

Answer: Yes, that's a good testing approach. You're trying to verify two separate behaviors:
1. The function returns an independent copy rather than a reference to the original array.
2. Modifying the returned array does not affect the original.
Your idea of setting every element to 999 is a good way to test the second behavior.

One important distinction
The first assertion checks that your function didn't modify the original while performing its operation.
The second assertion checks that the returned array doesn't share the same underlying data as the original.
You can also check that the returned array initially contains the expected updated values:
assert np.array_equal(result, expected_values)
Do this before setting result[:] = 999.
That way, your test verifies both that the function updates the copy correctly and that the copy is independent of the original.

What I changed: 
Used this to build my code on.