from controller import run_flight, compute_metrics
import matplotlib.pyplot as plt
import random

random.seed(1)         
PERIOD = 500            
TRIALS = 20             
jitters = list(range(0, 401, 50))  

fail_pct = []
crash_pct = []
for jitter in jitters:
    fails = 0
    crashes = 0
    for trial in range(TRIALS):
        times, heights = run_flight(PERIOD, jitter=jitter)
        overshoot, settling_time, final_error, crashed = compute_metrics(times, heights)
        if crashed:
            crashes += 1
        if crashed or settling_time is None:
            fails += 1
    fail_pct.append(100 * fails / TRIALS)
    crash_pct.append(100 * crashes / TRIALS)
    print(f"Jitter ±{jitter} ms: {fails}/{TRIALS} failed, {crashes}/{TRIALS} crashed")

plt.plot(jitters, fail_pct, marker="o", label="Failed (didn't settle or crashed)")
plt.plot(jitters, crash_pct, marker="o", label="Crashed")
plt.xlabel("Jitter (± ms)")
plt.ylabel("Flights (%)")
plt.title(f"Effect of jitter, period {PERIOD} ms, {TRIALS} flights each")
plt.legend()
plt.ylim(0, 100)
plt.savefig("jitter_sweep.png")
plt.show()