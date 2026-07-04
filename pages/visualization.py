import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Load Dataset
iris = load_iris()

df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

df["Species"] = iris.target
df["Species"] = df["Species"].map({
    0: "Setosa",
    1: "Versicolor",
    2: "Virginica"
})

st.title("📊 Dataset Visualizations")

st.write("""
Explore the Iris dataset through interactive charts.
""")

st.markdown("---")

# ============================
# Dataset Preview
# ============================

st.subheader("📋 Dataset Preview")

st.dataframe(df)

st.markdown("---")

# ============================
# Species Distribution
# ============================

st.subheader("🌸 Species Distribution")

species_count = df["Species"].value_counts()

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(
    species_count.index,
    species_count.values
)

ax.set_xlabel("Species")
ax.set_ylabel("Count")
ax.set_title("Number of Flowers in Each Species")

st.pyplot(fig)

st.markdown("---")

# ============================
# Feature Selection
# ============================

st.subheader("📈 Compare Features")

feature = st.selectbox(
    "Select Feature",
    iris.feature_names
)

fig, ax = plt.subplots(figsize=(7,4))

for species in df["Species"].unique():

    data = df[df["Species"] == species]

    ax.hist(
        data[feature],
        alpha=0.6,
        label=species
    )

ax.set_xlabel(feature)
ax.set_ylabel("Frequency")
ax.legend()

st.pyplot(fig)

st.markdown("---")

# ============================
# Dataset Statistics
# ============================

st.subheader("📑 Statistical Summary")

st.dataframe(df.describe())