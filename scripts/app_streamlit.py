import streamlit as st
import pandas as pd
import os

# ----------------------
# Load cleaned dataset
# ----------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/UFC_Fighters_Cleaned.csv")

# ----------------------
# Streamlit Layout
# ----------------------
st.title("🥊 UFC Fighters Analysis Dashboard")

# Load dataset
if os.path.exists("data/UFC_Fighters_Cleaned.csv"):
    df = load_data()
    st.success(f"Loaded dataset with {df.shape[0]} fighters and {df.shape[1]} features")
    st.dataframe(df.head())
else:
    st.error("⚠️ Run preprocessing.py first to generate cleaned dataset.")
    st.stop()

# ----------------------
# Fighter Comparison Section
# ----------------------
st.header("👊 Fighter Comparison")

fighter_col = "name"  # Change if your column is named differently
fighter_1 = st.sidebar.selectbox("Select Fighter 1", df[fighter_col].unique())
fighter_2 = st.sidebar.selectbox("Select Fighter 2", df[fighter_col].unique())

f1 = df[df[fighter_col] == fighter_1].iloc[0]
f2 = df[df[fighter_col] == fighter_2].iloc[0]

col1, col2 = st.columns(2)

with col1:
    st.subheader(fighter_1)
    st.write(f1)

with col2:
    st.subheader(fighter_2)
    st.write(f2)

# ----------------------
# Visualizations
# ----------------------
st.header("📊 Visualizations")

if os.path.exists("visuals"):
    st.image("visuals/height_distribution.png", caption="Height Distribution")
    st.image("visuals/weight_distribution.png", caption="Weight Distribution")
    st.image("visuals/weight_boxplot.png", caption="Weight Outliers")
    st.image("visuals/height_boxplot.png", caption="Height Outliers")
    st.image("visuals/wins_distribution.png", caption="Wins Distribution")
    st.image("visuals/height_vs_weight.png", caption="Height vs Weight by Stance")
    st.image("visuals/stance_distribution.png", caption="Fighter Stance Distribution")
    st.image("visuals/correlation_heatmap.png", caption="Correlation Heatmap")
else:
    st.warning("⚠️ No visuals found. Run preprocessing.py first.")
