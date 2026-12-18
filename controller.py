from physics import step, WEIGHT, DELTA_T
import matplotlib.pyplot as plt

TARGET = 1.0
KP = 2.0
height = 0.0
velocity = 0.0
times = []
heights = []

# Calculates thrust per step to reach target
def p_controller(height, target):
    error = target - height
    return WEIGHT + KP * error

for i in range(5000):
    height, velocity = step(height, velocity, p_controller(height, TARGET))
    times.append((i + 1) * DELTA_T)
    heights.append(height)

# Create the graph
plt.plot(times, heights)
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.title("Drone height with P controller")
plt.axhline(TARGET, linestyle="--")
plt.show()