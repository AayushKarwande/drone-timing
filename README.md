# drone-timing

What happens to a drone when its flight computer runs late?

This project simulates a drone holding a target height and measures how control timing (how often the controller runs, how late its commands arrive, how uneven its timing is, and how often updates go missing) decides whether the drone settles, wobbles, or crashes.

## Highlights

- A drone stays stable as long as its total delay stays under about 350 ms, where total delay is the latency plus half the control period.
- Holding the last good command survives up to 50% missed updates, while cutting power on a missed update fails 95% of flights at just 10% missed.
- A cheap fallback controller beats doing nothing by a huge margin, but it does slightly worse than simply holding the last good command.
- Timing jitter is harmless until it gets large: at a 500 ms period, flights only start failing past ±250 ms of jitter.
- The tilt axis breaks at a period of about 200 to 250 ms, while height survives up to about 650 ms, so the most sensitive axis sets the timing budget.

## Overview

Real drones run their control loop on a computer that shares time with other tasks, so control updates can come late, unevenly, or not at all. This project asks how much timing trouble a simple drone controller can tolerate before it fails, and which strategies help when updates go missing.

The simulation has three parts. `physics.py` models a 0.5 kg drone moving straight up and down, stepping forward 1 ms at a time, with thrust limited to twice its weight. `controller.py` adds a PID controller that tries to hold the drone at 1 m, plus four timing knobs: the control period, the latency before a command reaches the motors, random jitter in the period, and a miss rate for dropped updates. Each flight lasts 10 seconds and is scored on overshoot, settling time, final error, and whether it crashed. `tilt.py` applies the same idea to the drone's lean angle.

As a baseline, the PID controller at a 10 ms period with no delay has 16.6% overshoot, settles in 4.649 s, and ends with a final error of 0.0001 m.

### Author

This is a research project for Prof. Mok, written by Aayush Karwande.

## Results

A flight counts as a failure if the drone crashes or never settles within 2% of the target height.

### Crash boundary

![Crash boundary](crash_boundary.png)

Sweeping the control period (50 to 1000 ms) against latency (0 to 600 ms) shows a clear edge between stable and unstable flights. The edge falls roughly where latency plus half the period is about 350 ms. With no latency the drone fails at a period of about 650 ms, and with a fast period it fails at a latency of about 350 ms.

### Jitter

![Jitter sweep](jitter_sweep.png)

At a 500 ms period (20 flights per point), the drone has no failures up to ±250 ms of jitter. Failures then rise to 5% at ±300 ms, 10% at ±350 ms, and 40% at ±400 ms, with 25% of flights crashing. At a 400 ms period there are no failures even at ±400 ms, so jitter matters most when the drone is already close to the crash boundary.

### Hold vs skip

![Hold vs skip](hold_vs_skip.png)

At a 100 ms period (20 flights per point), the drone either holds the last command or skips it by cutting thrust to zero when an update is missed. Hold has no failures up to 50% missed updates, then 55% failures at 80% missed and 100% at 90%. Skip fails 95% of flights at just 10% missed.

### Fallback

![Fallback](fallback.png)

The fallback mode runs a cheap P-only controller when the full PID update is missed. It has no failures up to 40% missed, then 15%, 35%, 65%, and 80% failures at 50%, 60%, 70%, and 80% missed. That is far better than skip but slightly worse than hold. P-only control has no braking term, so every missed update gives the drone a push with no brakes and it overshoots. Holding reuses the last full PID command, which already had braking built in. A fresh but crude command can lose to a stale but careful one.

### Tilt

![Tilt period](tilt_period.png)

The tilt model starts the drone leaning about 11 degrees and counts a crash if it leans past about 29 degrees. At 10 and 100 ms periods it levels out within about half a second. At 200 ms it never settles and the wobble slowly grows, and at 250 ms it swings harder each time and crashes in under a second. Tilt responds much faster than height, so it needs much faster control.

## Installation

You need Python 3.11.

```
git clone https://github.com/AayushKarwande/drone-timing.git
cd drone-timing
pip install matplotlib
```

## Usage

Run each script from the project folder. Each one prints its results and opens a graph, and the experiment scripts also save their graph as a PNG.

| Command | What it does |
| --- | --- |
| `python physics.py` | Runs the drop, hover, and climb physics tests |
| `python plot_all.py` | Plots the three physics tests together |
| `python controller.py` | Flies one PID flight at a 10 ms period and prints its metrics |
| `python sweep.py` | Sweeps period against latency and saves `crash_boundary.png` |
| `python jitter_sweep.py` | Tests jitter at a 500 ms period and saves `jitter_sweep.png` |
| `python hold_vs_skip.py` | Compares hold and skip on missed updates and saves `hold_vs_skip.png` |
| `python fallback.py` | Compares hold, skip, and fallback and saves `fallback.png` |
| `python tilt.py` | Tests the tilt axis at four periods and saves `tilt_period.png` |

## Next steps

- Test the same timing limits on real drone hardware.
- Extend the simulation to full 3D flight, with height and tilt running together on one shared computer.
- Try smarter fallback strategies, such as a fallback controller that includes braking.

Questions and feedback are welcome. Please open an issue on this repository.
