from controller import run_flight, compute_metrics
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

periods = list(range(50, 1001, 50))     # 50, 100, ..., 1000 ms
latencies = list(range(0, 601, 50))     # 0, 50, ..., 600 ms

grid = []
for latency in latencies:
    row = []
    for period in periods:
        times, heights = run_flight(period, latency)
        overshoot, settling_time, final_error, crashed = compute_metrics(times, heights)
        if crashed:
            result = 2          # crashed
        elif settling_time is None:
            result = 1          # wobbling, never settled
        else:
            result = 0          # settled
        row.append(result)
    grid.append(row)
    print(f"Latency {latency} ms done")

colors = ListedColormap(["green", "gold", "red"])
plt.imshow(grid, origin="lower", cmap=colors, vmin=0, vmax=2,
           aspect="auto", extent=[25, 1025, -25, 625])
plt.xlabel("Control period (ms)")
plt.ylabel("Latency (ms)")
plt.title("Green = settles, yellow = wobbles, red = crashes")
plt.savefig("crash_boundary.png")
plt.show()