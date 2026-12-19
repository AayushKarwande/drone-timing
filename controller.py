from physics import step, WEIGHT, DELTA_T
import matplotlib.pyplot as plt
import random

CONTROL_PERIOD = 100
LATENCY = 0
JITTER = 0
MISS_RATE = 0.9
next_update = 0
last_update = -CONTROL_PERIOD
TARGET = 1.0
KP = 2.0
KD = 1.5 
KI = 1.0
height = 0.0
velocity = 0.0
thrust = 0.0
motor_thrust = 0.0
integral = 0.0
times = []
heights = []
pending = []

# Calculates thrust per step to reach target
def p_controller(height, target):
    error = target - height
    return WEIGHT + KP * error

# Calculates thrust to not overshoot target
def pd_controller(height, velocity, target):
    error = target - height
    return WEIGHT + (KP * error) - (KD * velocity)


# Builds up over time to remove any leftover gap
def pid_controller(height, velocity, target, integral, dt):
    error = target - height
    integral = integral + error * DELTA_T * dt
    thrust = 0.9 * WEIGHT + (KP * error) - (KD * velocity) + (KI * integral)
    return thrust, integral

# Turns a flight into 4 numbers: overshoot, settling time, final error, crash
def compute_metrics(times, heights):
    # 1. Overshoot: how far past the target it went, as a %
    overshoot = (max(heights) - TARGET) / TARGET * 100

    # 2. Settling time: last moment it was more than 2% away from the target
    settling_time = 0.0
    for t, h in zip(times, heights):
        if abs(h - TARGET) > 0.02 * TARGET:
            settling_time = t
    if settling_time == times[-1]:
        settling_time = None   # still outside the band at the end, so it never settled

    # 3. Steady-state error: how far off it is at the very end
    final_error = abs(heights[-1] - TARGET)

    # 4. Crash: it took off (went above 0.1 m) and later hit the ground
    crashed = False
    took_off = False
    for h in heights:
        if h > 0.1:
            took_off = True
        if took_off and h <= 0.0:
            crashed = True

    return overshoot, settling_time, final_error, crashed

for i in range(10000):
    if i >= next_update:
        if random.random() >= MISS_RATE:
            dt = max(i - last_update, 1)
            thrust, integral = pid_controller(height, velocity, TARGET, integral, dt)
            pending.append([i + LATENCY, thrust])
            last_update = i
        gap = CONTROL_PERIOD + random.randint(-JITTER, JITTER)
        next_update = i + max(gap, 1)

    while pending and pending[0][0] <= i:
        motor_thrust = pending.pop(0)[1]

    height, velocity = step(height, velocity, motor_thrust)
    times.append((i + 1) * DELTA_T)
    heights.append(height)

overshoot, settling_time, final_error, crashed = compute_metrics(times, heights)
print(f"Miss rate:      {MISS_RATE * 100:.0f} %")
print(f"Jitter:         ±{JITTER} ms")
print(f"Latency:        {LATENCY} ms")
print(f"Control period: {CONTROL_PERIOD} ms")
print(f"Overshoot:      {overshoot:.1f} %")
print(f"Settling time:  {settling_time} s")
print(f"Final error:    {final_error:.4f} m")
print(f"Crashed:        {crashed}")

# Create the graph
plt.plot(times, heights)
plt.xlabel("Time (s)")
plt.ylabel("Height (m)")
plt.title(f"PID, period {CONTROL_PERIOD} ms, miss rate {MISS_RATE * 100:.0f}%")
plt.axhline(TARGET, linestyle="--")
plt.show() 