import numpy as np

def translate(x, y, dx, dy):
    return x + dx, y + dy

def rotate(x, y, angle):
    rad = np.radians(angle)
    xr = x*np.cos(rad) - y*np.sin(rad)
    yr = x*np.sin(rad) + y*np.cos(rad)
    return xr, yr

def scale(x, y, sx, sy):
    return x * sx, y * sy

def reflect(x, y, axis):
    if axis == "x":
        return x, -y
    if axis == "y":
        return -x, y
    return x, y