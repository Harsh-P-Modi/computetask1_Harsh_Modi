import streamlit as st
import pandas as pd
from scripts.preprocessing import (
    load_data,
    plot_height_distribution,
    plot_weight_distribution,
    plot_weight_boxplot,
    plot_height_boxplot
)

st.title("UFC Fighter Analysis – EDA")

df = load_data()

st.subheader("Height Distribution")
st.pyplot(plot_height_distribution(df))

st.subheader("Weight Distribution")
st.pyplot(plot_weight_distribution(df))

st.subheader("Height Outliers (Boxplot)")
st.pyplot(plot_height_boxplot(df))

st.subheader("Weight Outliers (Boxplot)")
st.pyplot(plot_weight_boxplot(df))

# Load dataset
df = pd.read_csv(r"C:\Users\harsh\Desktop\ufc-fighter-analysis\data\UFC_Fighters_Cleaned.csv")

# Use the 'name' column for fighter selection
fighter_col = "name"

fighter_1 = st.sidebar.selectbox("Select Fighter 1", df[fighter_col].unique())
fighter_2 = st.sidebar.selectbox("Select Fighter 2", df[fighter_col].unique())

f1 = df[df[fighter_col] == fighter_1].iloc[0]
f2 = df[df[fighter_col] == fighter_2].iloc[0]

st.write("Fighter 1 details:", f1)
st.write("Fighter 2 details:", f2)
