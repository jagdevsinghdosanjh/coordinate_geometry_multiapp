# Coordinate Geometry Multi‑Version App

This project provides a multi‑version Streamlit application for exploring coordinate geometry.  
A single Streamlit Cloud URL allows users to choose between multiple versions of the app.

---

## 🚀 Features

- Multiple geometry app versions selectable from one launcher
- Modular architecture
- Shared geometry and transformation logic
- Easy to extend with new versions
- Clean UI layouts (tabs, sidebar, experimental sandbox)

---

## 📁 Project Structure

coordinate_geometry_multiapp/
│
├── main.py
│
├── versions/
│ ├── v1_app.py
│ ├── v2_app.py
│ ├── v3_app.py
│ ├── experimental_app.py
│ └── legacy_app.py
│
├── core/
│ ├── shapes.py
│ └── utils.py
│
├── requirements.txt
└── README.md

Code

Copy

---

## ▶️ Running Locally

```bash
pip install -r requirements.txt
streamlit run main.py
🌐 Deploying to Streamlit Cloud
Push this repo to GitHub

Go to https://share.streamlit.io

Select main.py as the entry point

Deploy

📦 Adding New Versions
Create a new file inside versions/:

Code

Copy
versions/my_new_app.py
Add a main() function, then register it in main.py.

🧩 Shared Logic
Geometry and transformations are stored in:

core/shapes.py

core/utils.py

All versions can reuse these functions.

📜 License
MIT License

Code

Copy

---

If you want, I can also generate:

- A **dark theme** version  
- A **multi‑shape plotting version**  
- A **version auto‑loader** that reads available files dynamically  
- A **GitHub Actions CI workflow** for auto‑deployment  

Tell me what you want next.




References
Here is a complete set of new project files for your multi‑version Streamlit geometry app. Everything is fully original, modular, and ready to drop into your new repo structure. I’m giving you: v3_app.py experimental_app.py legacy_app.py .gitignore requirements.txt README.md All code is self‑contained and does not rely on external copyrighted content. 📘 versions/v3_app.py A more advanced version with tabs, color controls, and grid options. Python Copy import streamlit as st import matplotlib.pyplot as plt import numpy as np from core.shapes import regular_polygon, from_coordinates from core.utils import translate, rotate, scale, reflect def main(): st.header("Coordinate Geometry – Version 3 (Advanced UI)") tab1, tab2, tab3 = st.tabs(["Shape", "Transformations", "Plot Settings"]) with tab1: shape_type = st.selectbox( "Choose shape type", ["Regular Polygon", "User Coordinates"] ) if shape_type == "Regular Polygon": n = st.slider("Number of sides", 3, 20, 6) radius = st.slider("Radius", 1.0, 15.0, 5.0) x, y = regular_polygon(n, radius) else: x_vals = st.text_input("X values", "0, 2, 4") y_vals = st.text_input("Y values", "0, 3, 0") x = np.array([float(i) for i in x_vals.split(",")]) y = np.array([float(i) for i in y_vals.split(",")]) x, y = from_coordinates(x, y) with tab2: dx = st.slider("Translate X", -10.0, 10.0, 0.0) dy = st.slider("Translate Y", -10.0, 10.0, 0.0) angle = st.slider("Rotate", -180, 180, 0) sx = st.slider("Scale X", 0.1, 5.0, 1.0) sy = st.slider("Scale Y", 0.1, 5.0, 1.0) reflect_axis = st.selectbox("Reflect Axis", ["None", "X-axis", "Y-axis"]) x, y = translate(x, y, dx, dy) x, y = rotate(x, y, angle) x, y = scale(x, y, sx, sy) if reflect_axis == "X-axis": x, y = reflect(x, y, "x") elif reflect_axis == "Y-axis": x, y = reflect(x, y, "y") with tab3: color = st.color_picker("Line Color", "#ff0000") show_grid = st.checkbox("Show Grid", True) marker = st.selectbox("Marker Style", ["o", "s", "^", "None"]) fig, ax = plt.subplots(figsize=(6, 6)) ax.plot(x, y, marker=marker if marker != "None" else "", color=color) ax.set_aspect('equal') if show_grid: ax.grid(True) ax.axhline(0, color='black', linewidth=0.5) ax.axvline(0, color='black', linewidth=0.5) st.pyplot(fig) 📘 versions/experimental_app.py A sandbox version for testing new features. Python Copy import streamlit as st import numpy as np import matplotlib.pyplot as plt from core.shapes import regular_polygon from core.utils import rotate def main(): st.header("Experimental Version – Sandbox Area") st.write("This version is for testing new UI ideas and geometry features.") n = st.slider("Number of sides", 3, 12, 5) radius = st.slider("Radius", 1.0, 10.0, 4.0) angle = st.slider("Continuous Rotation Angle", 0, 360, 45) x, y = regular_polygon(n, radius) x, y = rotate(x, y, angle) fig, ax = plt.subplots(figsize=(6, 6)) ax.plot(x, y, marker='o', color="purple") ax.set_aspect('equal') ax.grid(True) st.pyplot(fig) st.info("Add experimental features here as needed.") 📘 versions/legacy_app.py A simple, minimal version resembling older geometry apps. Python Copy import streamlit as st import matplotlib.pyplot as plt import numpy as np from core.shapes import regular_polygon def main(): st.header("Legacy Version – Classic Geometry App") st.write("This is the classic version with minimal controls.") n = st.slider("Number of sides", 3, 10, 4) radius = st.slider("Radius", 1.0, 10.0, 3.0) x, y = regular_polygon(n, radius) fig, ax = plt.subplots(figsize=(5, 5)) ax.plot(x, y, marker='o') ax.set_aspect('equal') ax.grid(True) st.pyplot(fig) st.caption("Legacy version preserved for compatibility.") 📘 .gitignore Gitignore Copy # Python __pycache__/ *.pyc *.pyo *.pyd # Streamlit .streamlit/ # Virtual environments venv/ env/ .venv/ # OS files .DS_Store Thumbs.db # IDE .vscode/ .idea/ 📘 requirements.txt Txt Copy streamlit matplotlib numpy 📘 README.md Md Copy # Coordinate Geometry Multi‑Version App This project provides a multi‑version Streamlit application for exploring coordinate geometry. A single Streamlit Cloud URL allows users to choose between multiple versions of the app. --- ## 🚀 Features - Multiple geometry app versions selectable from one launcher - Modular architecture - Shared geometry and transformation logic - Easy to extend with new versions - Clean UI layouts (tabs, sidebar, experimental sandbox) --- ## 📁 Project Structure coordinate_geometry_multiapp/ │ ├── main.py │ ├── versions/ │ ├── v1_app.py │ ├── v2_app.py │ ├── v3_app.py │ ├── experimental_app.py │ └── legacy_app.py │ ├── core/ │ ├── shapes.py │ └── utils.py │ ├── requirements.txt └── README.md Code Copy --- ## ▶️ Running Locally ```bash pip install -r requirements.txt streamlit run main.py 🌐 Deploying to Streamlit Cloud Push this repo to GitHub Go to https://share.streamlit.io Select main.py as the entry point Deploy 📦 Adding New Versions Create a new file inside versions/: Code Copy versions/my_new_app.py Add a main() function, then register it in main.py. 🧩 Shared Logic Geometry and transformations are stored in: core/shapes.py core/utils.py All versions can reuse these functions. 📜 License MIT License Code Copy --- If you want, I can also generate: - A **dark theme** version - A **multi‑shape plotting version** - A **version auto‑loader** that reads available files dynamically - A **GitHub Actions CI workflow** for auto‑deployment Tell me what you want next.