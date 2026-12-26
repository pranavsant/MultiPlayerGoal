import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots()       # fig is the window, ax is the drawing area
ax.set_xlim(0, 6)
ax.set_ylim(0, 6)
ax.set_aspect("equal")         # 1 m is the same length both ways, so circles look round

ax.add_patch(plt.Circle((3, 1), 0.5, color="green"))   # center, radius, color

ball = plt.Circle((0, 2), 0.3, color="red")            # keep a name so we can move it
ax.add_patch(ball)

for x in range(6):
    ball.center = (x, 2)       # move it
    plt.pause(0.5)             # redraw, then wait 0.5 s

plt.show()                     # keep the window open at the end