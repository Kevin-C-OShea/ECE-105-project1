print("Test script started")

from pso import Swarm, Rastrigin

swarm = Swarm(Rastrigin(dim=5), n_particles=30)

print("Swarm created")
swarm.step()
print("Step completed")