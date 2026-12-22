import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from core.shapes import from_coordinates
from core.utils import translate, rotate

def main():
    st.header("Coordinate Geometry – Version 2 (User Coordinates Only)")

    x_vals = st.sidebar.text_input("X values", "0, 2, 4")
    y_vals = st.sidebar.text_input("Y values", "0, 3, 0")

    x = np.array([float(i) for i in x_vals.split(",")])
    y = np.array([float(i) for i in y_vals.split(",")])

    x, y = from_coordinates(x, y)

    dx = st.sidebar.slider("Translate X", -10.0, 10.0, 0.0)
    dy = st.sidebar.slider("Translate Y", -10.0, 10.0, 0.0)
    angle = st.sidebar.slider("Rotate", -180, 180, 0)

    x, y = translate(x, y, dx, dy)
    x, y = rotate(x, y, angle)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x, y, marker='o')
    ax.set_aspect('equal')
    ax.grid(True)

    st.pyplot(fig)