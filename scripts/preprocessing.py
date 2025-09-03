import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ----------------------
# Ensure output dirs exist
# ----------------------
os.makedirs("data", exist_ok=True)
os.makedirs("visuals", exist_ok=True)

# ----------------------
# Data loading
# ----------------------
def load_data():
    return pd.read_csv("data/ufc-fighters-statistics.csv")

# ----------------------
# Cleaning Function
# ----------------------
def clean_data(df):
    # Drop duplicates
    df = df.drop_duplicates()

    # Fill missing numerical values with median
    num_cols = df.select_dtypes(include=[np.number]).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    # Fill missing categorical values with mode
    cat_cols = df.select_dtypes(exclude=[np.number]).columns
    if len(cat_cols) > 0:
        df[cat_cols] = df[cat_cols].fillna(df[cat_cols].mode().iloc[0])

    # Convert Height & Weight (remove units if present)
    if "Height" in df.columns:
        df["Height"] = df["Height"].astype(str).str.replace("cm", "", regex=False).astype(float)
        df.rename(columns={"Height": "height_cm"}, inplace=True)

    if "Weight" in df.columns:
        df["Weight"] = df["Weight"].astype(str).str.replace("kg", "", regex=False).astype(float)
        df.rename(columns={"Weight": "weight_in_kg"}, inplace=True)

    # Fix date_of_birth
    if "date_of_birth" in df.columns:
        df["date_of_birth"] = pd.to_datetime(df["date_of_birth"], errors="coerce")

    # Ensure stance is categorical if exists
    if "stance" in df.columns:
        df["stance"] = df["stance"].astype("category")

    # Outlier handling (cap at 99th percentile)
    for col in ["height_cm", "weight_in_kg", "reach_in_cm"]:
        if col in df.columns:
            upper_limit = df[col].quantile(0.99)
            df[col] = np.where(df[col] > upper_limit, upper_limit, df[col])

    return df

# ----------------------
# Visualization Functions
# ----------------------
def plot_height_distribution(df):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["height_cm"], bins=30, kde=True, ax=ax, color="skyblue")
    ax.set_title("Height Distribution")
    ax.set_xlabel("Height (cm)")
    ax.set_ylabel("Count")
    fig.savefig("visuals/height_distribution.png")
    plt.close(fig)

def plot_weight_distribution(df):
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df["weight_in_kg"], bins=30, kde=True, ax=ax, color="salmon")
    ax.set_title("Weight Distribution")
    ax.set_xlabel("Weight (kg)")
    ax.set_ylabel("Count")
    fig.savefig("visuals/weight_distribution.png")
    plt.close(fig)

def plot_boxplots(df):
    if "weight_in_kg" in df.columns:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.boxplot(x=df["weight_in_kg"], ax=ax, color="lightgreen")
        ax.set_title("Weight Outliers (Boxplot)")
        fig.savefig("visuals/weight_boxplot.png")
        plt.close(fig)

    if "height_cm" in df.columns:
        fig, ax = plt.subplots(figsize=(6, 4))
        sns.boxplot(x=df["height_cm"], ax=ax, color="violet")
        ax.set_title("Height Outliers (Boxplot)")
        fig.savefig("visuals/height_boxplot.png")
        plt.close(fig)

def plot_additional_eda(df):
    # Wins distribution
    if "wins" in df.columns:
        plt.figure(figsize=(8,5))
        sns.histplot(df["wins"], bins=30, kde=True)
        plt.title("Distribution of Fighter Wins")
        plt.savefig("visuals/wins_distribution.png")
        plt.close()

    # Height vs Weight
    if "height_cm" in df.columns and "weight_in_kg" in df.columns:
        plt.figure(figsize=(8,6))
        sns.scatterplot(data=df, x="height_cm", y="weight_in_kg", hue="stance", alpha=0.7)
        plt.title("Height vs Weight Colored by Stance")
        plt.savefig("visuals/height_vs_weight.png")
        plt.close()

    # Stance distribution
    if "stance" in df.columns:
        plt.figure(figsize=(7,5))
        df["stance"].value_counts().plot(kind="bar", color="orange")
        plt.title("Fighter Stance Distribution")
        plt.xlabel("Stance")
        plt.ylabel("Count")
        plt.savefig("visuals/stance_distribution.png")
        plt.close()

    # Correlation heatmap
    num_cols = df.select_dtypes(include=[np.number]).columns
    if len(num_cols) > 1:
        plt.figure(figsize=(10,8))
        sns.heatmap(df[num_cols].corr(), cmap="coolwarm", annot=False)
        plt.title("Correlation Heatmap of Numerical Stats")
        plt.savefig("visuals/correlation_heatmap.png")
        plt.close()
def load_data():
    return pd.read_csv("data/ufc-fighters-statistics.csv")

# ----------------------
# Main Pipeline
# ----------------------
if __name__ == "__main__":
    # 1. Load raw dataset
    raw_df = load_data()
    print("Initial shape:", raw_df.shape)

    # 2. Clean data
    df = clean_data(raw_df)
    print("After cleaning:", df.shape)

    # 3. Save cleaned dataset
    df.to_csv("data/UFC_Fighters_Cleaned.csv", index=False)
    print("✅ Cleaned dataset saved as data/UFC_Fighters_Cleaned.csv")

    # 4. Generate EDA visualizations
    plot_height_distribution(df)
    plot_weight_distribution(df)
    plot_boxplots(df)
    plot_additional_eda(df)

    print("📊 EDA visualizations saved in /visuals")
