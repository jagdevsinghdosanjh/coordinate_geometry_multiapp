import numpy as np

def regular_polygon(n, radius):
    angles = np.linspace(0, 2*np.pi, n, endpoint=False)
    x = radius * np.cos(angles)
    y = radius * np.sin(angles)

    x = np.append(x, x[0])
    y = np.append(y, y[0])

    return x, y

def from_coordinates(x, y):
    return np.append(x, x[0]), np.append(y, y[0])