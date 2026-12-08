import streamlit as st
import numpy as np
import pandas as pd
import joblib
from Bio.Align import substitution_matrices

blosum62 = substitution_matrices.load("BLOSUM62")

def get_blosum_score(wt, mt):
    return blosum62.get((wt, mt), blosum62.get((mt, wt), 0))

model = joblib.load("mlp_model.pkl")
scaler = joblib.load("scaler.pkl")

AMINO_ACIDS = ["A","C","D","E","F","G","H","I","K","L","M","N","P","Q","R","S","T","V","W","Y"]

st.title("Protein Mutation Stability Predictor")
st.write("Predicts ΔΔG (change in stability) for a single-point protein mutation.")

wt = st.selectbox("Wild-type amino acid:", AMINO_ACIDS)
mt = st.selectbox("Mutant amino acid:", AMINO_ACIDS, index=17)
pH = st.number_input("pH", min_value=0.0, max_value=14.0, value=7.0)
temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=100.0, value=25.0)

if st.button("Predict ΔΔG"):
    if wt == mt:
        st.success("Predicted ΔΔG: 0.00 kcal/mol")
        st.info("No Mutation (WT == MT) → Neutral")
    else:
        blosum_score = get_blosum_score(wt, mt)

        feature_dict = {"blosum_score": blosum_score, "ph": pH, "temp_c": temp}
        for aa in AMINO_ACIDS:
            feature_dict[f"wt_{aa}"] = 1 if wt == aa else 0
        for aa in AMINO_ACIDS:
            feature_dict[f"mt_{aa}"] = 1 if mt == aa else 0

        input_df = pd.DataFrame([feature_dict])
        input_scaled = scaler.transform(input_df)

        prediction = model.predict(input_scaled)[0]

        st.success(f"Predicted ΔΔG: {prediction:.2f} kcal/mol")
        if prediction > 0.5:
            st.info("Positive (> 0.5) → Destabilizing")
        elif prediction < -0.5:
            st.info("Negative (< -0.5) → Stabilizing")
        else:
            st.info("Near Zero (-0.5 to 0.5) → Neutral")
