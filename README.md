# 🧬 AI-Driven Prediction of Protein Stability Changes Upon Mutation (ΔΔG)

An end-to-end bioinformatics and machine learning pipeline that predicts experimental Gibbs free energy changes ($\Delta\Delta G$ in kcal/mol) and stability classes (**Decreased**, **Neutral**, **Increased**) for single-point amino acid substitutions without requiring 3D protein structures.

## 📊 Key Highlights
- **Curated Dataset (`final_database.csv`):** 6,267 sequence-verified single-point mutations harmonized from **FireProtDB**, **ProThermDB**, and **UniProtKB**.
- **Feature Engineering (`features.csv`):** 43 evolutionary and physicochemical descriptors (`BLOSUM62`, one-hot encoded wild-type/mutant residues, experimental `pH`, and `Temperature`).
- **Leak-Free Evaluation:** Quantified homologous data leakage by comparing random row-wise splits against protein-grouped splits (`GroupShuffleSplit` on `uniprot_id`).
- **Model Benchmarking:** Evaluated **Random Forest**, **XGBoost**, **SVM (RBF)**, and **Multi-Layer Perceptron (MLP)** against trivial baselines.
- **Explainable AI & Prototype (`app.py`):** Interpreted global and local predictions via **SHAP** and **LIME**, and built an interactive **Streamlit** web prototype.

## 🚀 How to Run the Web App Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Launch the Streamlit app:
```bash
streamlit run app.py
```
