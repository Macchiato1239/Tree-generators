
# Requirements:
# 1. Displaying -> pygame for UI display
# 2. R -> reload the simulation
# 3. Slowly place trees
# 4. and the main algorithm
# Course of action: render a window, draw a spot, get an algorithm, get a ring ui to show distance

from simulation import Simulation
tree_placer = Simulation()
tree_placer.start_loop()