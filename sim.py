import numpy as np
import matplotlib.pyplot as plt

dt = 0.05                          # seconds per step
top_speed = 1.0
max_accel = 2.0
velocity = np.array([0.0, 0.0])
position = np.array([2.0, 5.0])    # x, y in meters
target = np.array([6.0, 8.0])

positions = [position]

for step in range(600):
    to_target = target - position
    distance = np.linalg.norm(to_target)

    if distance < 0.2:
        print("covered at", round(step * dt, 2), "s, speed", round(np.linalg.norm(velocity), 2))
        break

    desired_speed = top_speed * min(1.0, distance)
    desired_velocity = (to_target / distance) * desired_speed

    acceleration = 2 * (desired_velocity - velocity)

    size = np.linalg.norm(acceleration)
    if size > max_accel:
        acceleration = (acceleration / size) * max_accel

    velocity = velocity + acceleration * dt

    speed = np.linalg.norm(velocity)
    if speed > top_speed:
        velocity = (velocity / speed) * top_speed

    position = position + velocity * dt

    positions.append(position)

fig, ax = plt.subplots()
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")         # so circles look round

ax.add_patch(plt.Circle(target, 0.2, color="green"))

robot = plt.Circle(positions[0], 0.2, color="blue")   # starts at the first position
ax.add_patch(robot)

for p in positions:
    robot.center = p           # move the robot to the next saved position
    plt.pause(dt)              # redraw, then wait one time step

plt.show()                     # keep the window open at the end