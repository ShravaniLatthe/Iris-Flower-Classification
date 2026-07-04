from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Iris AI",
    page_icon="🌸",
    layout="wide"
)

def load_css():
    css = Path("styles/style.css").read_text()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

load_css()


import streamlit as st

st.markdown("""
# 🌸 Iris AI

### Smart Flower Classification System

Predict Iris flower species instantly using Machine Learning.
""")

st.markdown("---")

st.write("""
Welcome to **Iris AI**!

This application predicts the species of an Iris flower using Machine Learning.

Navigate through the pages from the sidebar to:
- 🔍 Predict flower species
- 📊 Explore dataset visualizations
- 📈 View model performance
- 👩‍💻 Learn about the project
""")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🌺 Samples", "150")

with col2:
    st.metric("📊 Features", "4")

with col3:
    st.metric("🌼 Species", "3")

with col4:
    st.metric("🎯 Accuracy", "96.67%")

st.markdown("---")

st.info("""
### 🌸 Welcome!

This AI system predicts the species of an Iris flower based on four measurements.

Simply open **Prediction** from the sidebar and enter the flower measurements to get an instant prediction.
""")