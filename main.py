import streamlit as st
import importlib

st.title("Coordinate Geometry – Multi‑Version App Launcher")

st.sidebar.header("Choose App Version")

version = st.sidebar.selectbox(
    "Select a version to run:",
    [
        "Version 1",
        "Version 2",
        "Version 3",
        "Experimental",
        "Legacy"
    ]
)

version_map = {
    "Version 1": "versions.v1_app",
    "Version 2": "versions.v2_app",
    "Version 3": "versions.v3_app",
    "Experimental": "versions.experimental_app",
    "Legacy": "versions.legacy_app"
}

module_name = version_map[version]

app_module = importlib.import_module(module_name)

app_module.main()