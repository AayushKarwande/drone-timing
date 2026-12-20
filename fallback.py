from controller import run_flight, compute_metrics
import matplotlib.pyplot as plt
import random

random.seed(1)
PERIOD = 100
TRIALS = 20
miss_rates = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]

for mode in ["hold", "skip", "fallback"]:
    fail_pct = []
    for miss_rate in miss_rates:
        fails = 0
        for trial in range(TRIALS):
            times, heights = run_flight(PERIOD, miss_rate=miss_rate, on_miss=mode)
            overshoot, settling_time, final_error, crashed = compute_metrics(times, heights)
            if crashed or settling_time is None:
                fails += 1
        fail_pct.append(100 * fails / TRIALS)
        print(f"{mode}, miss {miss_rate * 100:.0f}%: {fails}/{TRIALS} failed")
    plt.plot([m * 100 for m in miss_rates], fail_pct, marker="o", label=mode)

plt.xlabel("Missed updates (%)")
plt.ylabel("Failed flights (%)")
plt.ylim(0, 100)
plt.title(f"Hold vs skip vs fallback, period {PERIOD} ms, {TRIALS} flights each")
plt.legend()
plt.savefig("fallback.png")
plt.show()