# UFC Fighters Dataset - Cleaning & Exploratory Data Analysis

## 📌 Project Overview
This project explores and analyzes a dataset of UFC fighters. The dataset includes fighter names, career stats, physical attributes, and fighting styles. The aim was to:
- Clean and preprocess the dataset (handle missing values, duplicates, outliers, data types).
- Explore fighter trends using statistical analysis and visualization.
- Draw insights into fighting styles and performance metrics.

---

## 🧹 Data Cleaning
1. **Missing values** were imputed:
   - Numerical → filled with median.
   - Categorical → filled with mode.
2. **Duplicates** were removed.
3. **Data types** fixed (e.g., `date_of_birth` → datetime, `stance` → category).
4. **Outliers** in `height_cm`, `weight_in_kg`, and `reach_in_cm` capped at the 99th percentile.

---

## 📊 Key Insights
- **Wins Distribution**: Most fighters cluster around low-to-mid win counts, with very few high-win fighters.
- **Height vs Weight**: Fighters show a proportional relationship between height and weight, with some stances (e.g., Orthodox) dominating.
- **Stance Distribution**: Orthodox stance is the most common, followed by Southpaw, indicating a traditional fighting style dominance.
- **Correlations**:
  - Positive correlation between `reach_in_cm` and `height_cm`.
  - `wins` correlate moderately with `significant_strikes_landed_per_minute`.
  - Defensive skills (`takedown_defense`, `strike_defence`) show weaker correlations with total wins.

---

## 📂 Visualizations
- `wins_distribution.png` → Distribution of fighter wins.
- `height_vs_weight.png` → Relationship between height, weight, and stance.
- `stance_distribution.png` → Popularity of different stances.
- `correlation_heatmap.png` → Correlations between fighter stats.

---

## 🚀 How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
