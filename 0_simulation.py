from model import *

import matplotlib.pyplot as plt
import matplotlib.animation as animation
from collections import deque
import time
import random
import numpy as np

import csv

n = 2

thresholds = [0.3, 0.5]
weights = [0.1]
presynapse = [0]
postsynapse = [1]
network = Network(n,thresholds=thresholds, presynapse=presynapse, postsynapse=postsynapse, weights=weights)

fig, ax = plt.subplots()

MAX_LENGTH = 1000
x_data = deque(maxlen=MAX_LENGTH)

probes = range(n)
y_data = {probe: deque(maxlen=MAX_LENGTH) for probe in probes}
lines = {}

for probe in probes:
    (line, ) = ax.plot([], [], lw=2)
    lines[probe] = line
    (lines[probe],) = ax.plot([], [], label=str(probe))

# Call ax.legend() ONCE here
ax.legend(loc="upper left")

ax.set_xlim(0, 1)
ax.set_ylim(-1.5, 1.5)
ax.set_xlabel("Time (s)")
ax.set_ylabel("Value")

t = 0

def get_new_values():
    return {probe: network.voltages[probe] for probe in probes}

def update(frame):
    network.voltages[0] += 0.1
    network.update()
    global t
    t += 0.01
    new_values = get_new_values()

    x_data.append(t)
    for probe in probes:
        y_data[probe].append(new_values[probe])
        lines[probe].set_data(x_data, y_data[probe])


    ax.set_xlim(max(0, t - 1), max(1, t))

    return list(lines.values())

ani = animation.FuncAnimation(fig, update, interval=1, blit=False)
plt.show()

with open("output.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(network.record_list["voltages"])