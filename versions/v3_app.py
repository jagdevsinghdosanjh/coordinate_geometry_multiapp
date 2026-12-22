import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from core.shapes import regular_polygon, from_coordinates
from core.utils import translate, rotate, scale, reflect

def main():
    st.header("Coordinate Geometry – Version 3 (Advanced UI)")

    tab1, tab2, tab3 = st.tabs(["Shape", "Transformations", "Plot Settings"])

    with tab1:
        shape_type = st.selectbox(
            "Choose shape type",
            ["Regular Polygon", "User Coordinates"]
        )

        if shape_type == "Regular Polygon":
            n = st.slider("Number of sides", 3, 20, 6)
            radius = st.slider("Radius", 1.0, 15.0, 5.0)
            x, y = regular_polygon(n, radius)

        else:
            x_vals = st.text_input("X values", "0, 2, 4")
            y_vals = st.text_input("Y values", "0, 3, 0")

            x = np.array([float(i) for i in x_vals.split(",")])
            y = np.array([float(i) for i in y_vals.split(",")])
            x, y = from_coordinates(x, y)

    with tab2:
        dx = st.slider("Translate X", -10.0, 10.0, 0.0)
        dy = st.slider("Translate Y", -10.0, 10.0, 0.0)
        angle = st.slider("Rotate", -180, 180, 0)
        sx = st.slider("Scale X", 0.1, 5.0, 1.0)
        sy = st.slider("Scale Y", 0.1, 5.0, 1.0)
        reflect_axis = st.selectbox("Reflect Axis", ["None", "X-axis", "Y-axis"])

        x, y = translate(x, y, dx, dy)
        x, y = rotate(x, y, angle)
        x, y = scale(x, y, sx, sy)

        if reflect_axis == "X-axis":
            x, y = reflect(x, y, "x")
        elif reflect_axis == "Y-axis":
            x, y = reflect(x, y, "y")

    with tab3:
        color = st.color_picker("Line Color", "#ff0000")
        show_grid = st.checkbox("Show Grid", True)
        marker = st.selectbox("Marker Style", ["o", "s", "^", "None"])

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x, y, marker=marker if marker != "None" else "", color=color)
    ax.set_aspect('equal')

    if show_grid:
        ax.grid(True)

    ax.axhline(0, color='black', linewidth=0.5)
    ax.axvline(0, color='black', linewidth=0.5)

    st.pyplot(fig)