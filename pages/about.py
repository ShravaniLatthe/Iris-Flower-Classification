import streamlit as st

st.title("👩‍💻 About Project")

st.markdown("---")

st.markdown("""
# 🌸 Iris AI

An intelligent Machine Learning application that predicts the species of an Iris flower based on its measurements.
""")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    st.subheader("📌 Project Details")

    st.write("""
- Project Type: Machine Learning Classification
- Algorithm: Logistic Regression
- Dataset: Iris Dataset
- Total Samples: 150
- Features: 4
- Classes: 3
    """)

with col2:

    st.subheader("🛠 Technologies Used")

    st.write("""
- Python
- Streamlit
- Scikit-Learn
- Pandas
- NumPy
- Matplotlib
- PIL
    """)

st.markdown("---")

st.subheader("🌼 Iris Species")

st.write("""
The model predicts among three flower species:

🌸 Setosa

🌺 Versicolor

🌹 Virginica
""")

st.markdown("---")

st.subheader("🎯 Project Objective")

st.info("""
The objective of this project is to demonstrate the complete Machine Learning workflow:

✔ Data Loading

✔ Data Exploration

✔ Data Visualization

✔ Model Training

✔ Model Evaluation

✔ Deployment using Streamlit
""")

st.markdown("---")

st.subheader("👩‍💻 Developer")

st.success("""
Shravani Latthe

Machine Learning Enthusiast

Python Developer

AI & Data Science Learner
""")

st.markdown("---")

st.subheader("🚀 Future Improvements")

st.write("""
- Deploy on Streamlit Cloud
- Add More ML Models
- Compare Multiple Algorithms
- Add Interactive Charts using Plotly
- Improve UI Design
""")