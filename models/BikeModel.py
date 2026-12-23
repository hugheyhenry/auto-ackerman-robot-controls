import numpy as np

class BikeModel():
    def __init__(self, L):
        self.L = L
        self.x = 0.0
        self.y = 0
        self.theta = 0.0

    def update(self, v, delta, dt):
        xdot = v * np.cos(self.theta)
        ydot = v * np.sin(self.theta)
        thetaDot = (v / self.L) * np.tan(delta)

        self.x += xdot * dt
        self.y += ydot * dt
        self.theta += thetaDot * dt

        return self.x, self.y, self.theta
