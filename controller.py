from physics import step, WEIGHT, DELTA_T
import matplotlib.pyplot as plt

CONTROL_PERIOD = 10
TARGET = 1.0
KP = 2.0
KD = 1.5 
KI = 1.0
height = 0.0
velocity = 0.0
thrust = 0.0
integral = 0.0
times = []
heights = []

# Calculates thrust per step to reach target
def p_controller(height, target):
    error = target - height
    return WEIGHT + KP * error

# Calculates thrust to not overshoot target
def pd_controller(height, velocity, target):
    error = target - height
    return WEIGHT + (KP * error) - (KD * velocity)


# Builds up over time to remove any leftover gap
def pid_controller(height, velocity, target, integral):
    error = target - height
    integral = integral + error * DELTA_T * CONTROL_PERIOD
    thrust = 0.9 * WEIGHT + (KP * error) - (KD * velocity) + (KI * integral)
    return thrust, integral

for i in range(10000):
    if i % CONTROL_PERIOD == 0:
        thrust, integral = pid_controller(height, velocity, TARGET, integral)

    height, velocity = step(height, velocity, thrust)
    times.append((i + 1) * DELTA_T)
    heights.append(height)

# Create the graph
plt.plot(times, heights)
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.title(f"PID controller, updated every {CONTROL_PERIOD} ms")
plt.axhline(TARGET, linestyle="--")
plt.show() 