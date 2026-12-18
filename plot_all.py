from physics import DELTA_T, step, WEIGHT
import matplotlib.pyplot as plt

# Create x, y values for plot
def simulate(start_height, thrust, steps):

    height = start_height
    velocity = 0
    times = []
    heights = []
    
    for i in range(steps):
        new_height, new_velocity = step(height, velocity, thrust)
        times.append((i + 1) * DELTA_T)
        heights.append(new_height)
        height, velocity = new_height, new_velocity

    return times, heights

# Create the 3 different x, y values going on the plot
time_a, height_a = simulate(10, 0, 3000)            # Test A
time_b, height_b = simulate(10, WEIGHT, 3000)       # Test B
time_c, height_c = simulate(10, 1.2 * WEIGHT, 3000) # Test C

# Create the graph
plt.plot(time_a, height_a, label="Test A: drop")
plt.plot(time_b, height_b, label="Test B: hover")
plt.plot(time_c, height_c, label="Test C: climb")
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.legend()
plt.title("Drone height: three thrust tests")
plt.show()
