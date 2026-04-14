import streamlit as st
import pandas as pd
import joblib
import glob

model = joblib.load("models/calorie_model.pkl")

files = glob.glob("FINAL FOOD DATASET/*.csv")
df = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)

st.set_page_config(page_title="Smart Nutrition Analyzer", layout="centered")

st.title("🍔 Smart Nutrition Analyzer")
st.write("Predict calories and receive health insights.")

food_name = st.selectbox("Select Food", df["Food Items"].unique())

quantity = st.number_input("Enter Quantity (grams)", min_value=1, value=100)

if st.button("Analyze Food"):

    row = df[df["Food Items"] == food_name].iloc[0]

    factor = quantity / 100

    carbs = row["Carbs"] * factor
    protein = row["Protein(g)"] * factor
    fat = row["Fat(g)"] * factor
    sugar = row["Freesugar(g)"] * factor
    fibre = row["Fibre(g)"] * factor
    chol = row["Cholestrol(mg)"] * factor
    calcium = row["Calcium(mg)"] * factor

    data = pd.DataFrame([{
        "Carbs": carbs,
        "Protein(g)": protein,
        "Fat(g)": fat,
        "Freesugar(g)": sugar,
        "Fibre(g)": fibre,
        "Cholestrol(mg)": chol,
        "Calcium(mg)": calcium,
        "caloric_density": fat*9 + protein*4 + carbs*4,
        "fat_ratio": fat/(fat+protein+carbs+1e-6),
        "protein_ratio": protein/(fat+protein+carbs+1e-6)
    }])

    prediction = model.predict(data)[0]

    st.success(f"🔥 Predicted Calories: {prediction:.2f} kcal")

    # Health Classification
    if prediction < 100:
        st.info("🥗 Low Calorie Food")
    elif prediction < 300:
        st.warning("🍛 Moderate Calorie Food")
    else:
        st.error("🍔 High Calorie Food")

    # Advice
    if sugar > 15:
        st.warning("⚠ High Sugar Content")
    elif fat > 20:
        st.warning("⚠ High Fat Content")
    else:
        st.success("✅ Balanced Nutritional Profile")

    # Breakdown
    st.subheader("Nutrition Breakdown")
    st.write(f"Protein: {protein:.2f} g")
    st.write(f"Carbs: {carbs:.2f} g")
    st.write(f"Fat: {fat:.2f} g")