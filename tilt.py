from physics import DELTA_T
import matplotlib.pyplot as plt

INERTIA = 0.01     # how hard the drone is to spin 
KP_T = 0.5         # push back toward level
KD_T = 0.1         # brake against spinning
START = 0.2        # starting lean, radians ~11 degrees
CRASH = 0.5        # leaning past this ~29 degrees -> crash

# Same idea as step(), but for turning
def tilt_step(angle, spin, torque):
    spin = spin + (torque / INERTIA) * DELTA_T
    angle = angle + spin * DELTA_T
    return angle, spin

def tilt_flight(period, latency=0):
    angle, spin, torque = START, 0.0, 0.0
    pending = []
    times, angles = [], []
    for i in range(5000):                  
        if i % period == 0:
            new_torque = KP_T * (0 - angle) - KD_T * spin
            pending.append([i + latency, new_torque])
        while pending and pending[0][0] <= i:
            torque = pending.pop(0)[1]
        angle, spin = tilt_step(angle, spin, torque)
        times.append((i + 1) * DELTA_T)
        angles.append(angle)
        if abs(angle) > CRASH:
            break
    return times, angles

if __name__ == "__main__":
    for period in [10, 100, 200, 250]:
        times, angles = tilt_flight(period)
        crashed = abs(angles[-1]) > CRASH
        print(f"Period {period} ms: crashed = {crashed}")
        plt.plot(times, angles, label=f"{period} ms")
    plt.axhline(0, linestyle="--")
    plt.ylim(-0.6, 0.6)
    plt.xlabel("Time (s)")
    plt.ylabel("Lean angle (rad)")
    plt.title("Tilt: effect of control period")
    plt.legend()
    plt.savefig("tilt_period.png")
    plt.show()