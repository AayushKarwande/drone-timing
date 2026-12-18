from physics import step, DELTA_T
import matplotlib.pyplot as plt

height = 10
velocity = 0.0
times = []
heights = []

for i in range(3000):

    new_height, new_velocity = step(height, velocity, 0)
    times.append((i + 1) * DELTA_T)
    heights.append(new_height)
    height, velocity = new_height, new_velocity

print(f"{len(heights)} ; {heights[-1]}")

plt.plot(times, heights)
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.title("Drop test from 10m ")
plt.show()