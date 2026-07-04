import streamlit as st
from PIL import Image
from utils.load_model import load_model

# Load trained model
model = load_model()

st.title("🔍 Iris Flower Prediction")

st.write("Enter the flower measurements below and click **Predict Species**.")

st.markdown("---")

with st.expander("📖 Feature Information"):

    st.write("""
**Sepal Length:** Length of the outer part of the flower.

**Sepal Width:** Width of the outer part of the flower.

**Petal Length:** Length of the colorful petal.

**Petal Width:** Width of the colorful petal.
""")

st.markdown("## 🌿 Flower Measurements")

col1, col2 = st.columns(2)

with col1:

    sepal_length = st.number_input(
        "🌿 Sepal Length (cm)",
        min_value=4.0,
        max_value=8.0,
        value=5.1,
        step=0.1
    )

    petal_length = st.number_input(
        "🌸 Petal Length (cm)",
        min_value=1.0,
        max_value=7.0,
        value=1.4,
        step=0.1
    )

with col2:

    sepal_width = st.number_input(
        "🌿 Sepal Width (cm)",
        min_value=2.0,
        max_value=4.5,
        value=3.5,
        step=0.1
    )

    petal_width = st.number_input(
        "🌸 Petal Width (cm)",
        min_value=0.1,
        max_value=2.5,
        value=0.2,
        step=0.1
    )

st.markdown("---")

if st.button("🚀 Predict Species", use_container_width=True):

    flower = [[
        sepal_length,
        sepal_width,
        petal_length,
        petal_width
    ]]

    prediction = model.predict(flower)
    probability = model.predict_proba(flower)

    predicted_species = prediction[0]
    confidence = max(probability[0]) * 100

    if predicted_species.lower() == "setosa":
        image = Image.open("assets/setosa.jpg")

    elif predicted_species.lower() == "versicolor":
        image = Image.open("assets/versicolor.jpg")

    else:
        image = Image.open("assets/virginica.jpg")

    st.markdown("---")

    left, right = st.columns([1.2, 1])

    with left:

        st.subheader("🎯 Prediction Result")

        st.metric(
            "🌼 Predicted Species",
            predicted_species.title()
        )

        st.metric(
            "🎯 Confidence",
            f"{confidence:.2f}%"
        )

        st.progress(confidence / 100)

        st.markdown("### Probability")

        species = ["Setosa", "Versicolor", "Virginica"]

        for i in range(3):
            st.write(f"**{species[i]}**")
            st.progress(float(probability[0][i]))

    with right:

        st.image(
            image,
            caption=f"🌸 {predicted_species.title()}",
            use_container_width=True
        )

    st.success("Prediction completed successfully!")

    st.balloons()