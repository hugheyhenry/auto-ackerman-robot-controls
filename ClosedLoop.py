import numpy as np
import numpy as np
import matplotlib.pyplot as plt
from BikeModel import BikeModel

# This code contrains a controller aiming for a y position of zero and a steering angle of zero based off of a starting point at x = 0, y = 0

# Initializing robot, setting params
L = 0.2
bot = BikeModel(L)
bot.y = 1.0

# Sim parameters, 20 second simulation
dt = 0.01
T = 20
time = np.arange(0, T, dt)

# Control objectives and gains
v = 0.3 # Bike forward velocity
kd = 0.5 # angular gain
kp = 0.7 # position gain

xHistory = [ ]
yHistory = [ ]
thetaHistory = [ ]

for t in time:
    delta = - kd * bot.theta - kp * bot.y 
    x, y, theta = bot.update(v, delta, dt)
    xHistory.append(x)
    yHistory.append(y)
    thetaHistory.append(theta)
    
plt.plot(xHistory, yHistory, label = "Sim Path")
plt.xlabel("X Position (m)")
plt.ylabel("Y Positon (m)")
plt.grid()
plt.legend()
plt.show()


