import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

from core.shapes import regular_polygon
from core.utils import rotate

def main():
    st.header("Experimental Version – Sandbox Area")

    st.write("This version is for testing new UI ideas and geometry features.")

    n = st.slider("Number of sides", 3, 12, 5)
    radius = st.slider("Radius", 1.0, 10.0, 4.0)
    angle = st.slider("Continuous Rotation Angle", 0, 360, 45)

    x, y = regular_polygon(n, radius)
    x, y = rotate(x, y, angle)

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x, y, marker='o', color="purple")
    ax.set_aspect('equal')
    ax.grid(True)

    st.pyplot(fig)

    st.info("Add experimental features here as needed.")