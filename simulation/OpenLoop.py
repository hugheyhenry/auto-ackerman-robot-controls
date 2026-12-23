import numpy as np
import numpy as np
import matplotlib.pyplot as plt
from BikeModel import BikeModel

# Initializing robot, setting params
L = 0.2
bot = BikeModel(L)

# Sim parameters, 20 second simulation
dt = 0.01
T = 20
time = np.arange(0, T, dt)

# Control objectives
v = 0.3 # Bike forward velocity
delta = np.deg2rad(15) # Turning angle (front wheel angle)

xHistory = [ ]
yHistory = [ ]
thetaHistory = [ ]

for t in time:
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


