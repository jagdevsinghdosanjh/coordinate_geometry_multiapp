import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from core.shapes import regular_polygon

def main():
    st.header("Legacy Version – Classic Geometry App")

    st.write("This is the classic version with minimal controls.")

    n = st.slider("Number of sides", 3, 10, 4)
    radius = st.slider("Radius", 1.0, 10.0, 3.0)

    x, y = regular_polygon(n, radius)

    fig, ax = plt.subplots(figsize=(5, 5))
    ax.plot(x, y, marker='o')
    ax.set_aspect('equal')
    ax.grid(True)

    st.pyplot(fig)

    st.caption("Legacy version preserved for compatibility.")