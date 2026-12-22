import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from core.shapes import regular_polygon
from core.utils import translate, rotate, scale, reflect

def main():
    st.header("Coordinate Geometry – Version 1")

    n = st.sidebar.slider("Number of sides", 3, 12, 5)
    radius = st.sidebar.slider("Radius", 1.0, 10.0, 4.0)

    x, y = regular_polygon(n, radius)

    dx = st.sidebar.slider("Translate X", -10.0, 10.0, 0.0)
    dy = st.sidebar.slider("Translate Y", -10.0, 10.0, 0.0)
    angle = st.sidebar.slider("Rotate", -180, 180, 0)
    sx = st.sidebar.slider("Scale X", 0.1, 5.0, 1.0)
    sy = st.sidebar.slider("Scale Y", 0.1, 5.0, 1.0)

    x, y = translate(x, y, dx, dy)
    x, y = rotate(x, y, angle)
    x, y = scale(x, y, sx, sy)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x, y, marker='o')
    ax.set_aspect('equal')
    ax.grid(True)

    st.pyplot(fig)