from physics import step, WEIGHT, DELTA_T
import matplotlib.pyplot as plt
import random

TARGET = 1.0
KP = 2.0
KD = 1.5
KI = 1.0

# Calculates thrust per step to reach target
def p_controller(height, target):
    error = target - height
    return WEIGHT + KP * error

# Calculates thrust to not overshoot target
def pd_controller(height, velocity, target):
    error = target - height
    return WEIGHT + (KP * error) - (KD * velocity)

# P pushes toward target, D brakes against speed, I removes leftover gap
def pid_controller(height, velocity, target, integral, dt):
    error = target - height
    integral = integral + error * DELTA_T * dt
    thrust = 0.9 * WEIGHT + (KP * error) - (KD * velocity) + (KI * integral)
    return thrust, integral

# Turns a flight into 4 numbers: overshoot, settling time, final error, crash
def compute_metrics(times, heights):
    overshoot = (max(heights) - TARGET) / TARGET * 100
    settling_time = 0.0
    for t, h in zip(times, heights):
        if abs(h - TARGET) > 0.02 * TARGET:
            settling_time = t
    if settling_time == times[-1]:
        settling_time = None
    final_error = abs(heights[-1] - TARGET)
    crashed = False
    took_off = False
    for h in heights:
        if h > 0.1:
            took_off = True
        if took_off and h <= 0.0:
            crashed = True
    return overshoot, settling_time, final_error, crashed

# One full 10 s flight with the given timing, returns times and heights
def run_flight(period, latency=0, jitter=0, miss_rate=0, on_miss="hold"):
    height = 0.0
    velocity = 0.0
    motor_thrust = 0.0
    integral = 0.0
    next_update = 0
    last_update = -period
    pending = []
    times = []
    heights = []

    for i in range(10000):
        if i >= next_update:
            if random.random() >= miss_rate:
                dt = max(i - last_update, 1)
                thrust, integral = pid_controller(height, velocity, TARGET, integral, dt)
                pending.append([i + latency, thrust])
                last_update = i
            elif on_miss == "skip":
                pending.append([i + latency, 0.0])
            elif on_miss == "fallback":
                pending.append([i + latency, p_controller(height, TARGET)])
            gap = period + random.randint(-jitter, jitter)
            next_update = i + max(gap, 1)

        while pending and pending[0][0] <= i:
            motor_thrust = pending.pop(0)[1]

        height, velocity = step(height, velocity, motor_thrust)
        times.append((i + 1) * DELTA_T)
        heights.append(height)

    return times, heights

if __name__ == "__main__":
    times, heights = run_flight(period=10, latency=0, jitter=0, miss_rate=0)
    overshoot, settling_time, final_error, crashed = compute_metrics(times, heights)
    print(f"Overshoot:      {overshoot:.1f} %")
    print(f"Settling time:  {settling_time} s")
    print(f"Final error:    {final_error:.4f} m")
    print(f"Crashed:        {crashed}")
    plt.plot(times, heights)
    plt.xlabel("Time (s)")
    plt.ylabel("Height (m)")
    plt.title("Single flight")
    plt.axhline(TARGET, linestyle="--")
    plt.show()