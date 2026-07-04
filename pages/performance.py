import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# -----------------------------
# Load Dataset
# -----------------------------
iris = load_iris()

X = iris.data
y = iris.target

# -----------------------------
# Train Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------
# Train Model
# -----------------------------
model = LogisticRegression(max_iter=200)

model.fit(X_train, y_train)

# -----------------------------
# Predictions
# -----------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

# -----------------------------
# Page
# -----------------------------
st.title("📈 Model Performance")

st.write("""
This page shows how well the Logistic Regression model performs on the Iris dataset.
""")

st.markdown("---")

# =============================
# Metrics
# =============================

st.subheader("🎯 Performance Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Accuracy",
        f"{accuracy*100:.2f}%"
    )

with col2:
    st.metric(
        "Training Samples",
        len(X_train)
    )

with col3:
    st.metric(
        "Testing Samples",
        len(X_test)
    )

st.markdown("---")

# =============================
# Classification Report
# =============================

st.subheader("📄 Classification Report")

report = classification_report(
    y_test,
    y_pred,
    target_names=iris.target_names,
    output_dict=True
)

report_df = pd.DataFrame(report).transpose()

st.dataframe(report_df, use_container_width=True)

st.markdown("---")

# =============================
# Confusion Matrix
# =============================

st.subheader("📊 Confusion Matrix")

fig, ax = plt.subplots(figsize=(6, 5))

ConfusionMatrixDisplay.from_predictions(
    y_test,
    y_pred,
    display_labels=iris.target_names,
    ax=ax
)

st.pyplot(fig)

st.markdown("---")

# =============================
# Model Summary
# =============================

st.subheader("🧠 Model Summary")

st.success(f"""
✔ Model Used : Logistic Regression

✔ Overall Accuracy : {accuracy*100:.2f}%

✔ Number of Classes : 3

✔ Number of Features : 4

✔ Dataset Size : 150 samples
""")