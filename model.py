import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, f1_score

# ---------------------------------------------------------------------------
# 1. Load Datasets
# ---------------------------------------------------------------------------
dataset_dir = "Dataset"

ext_cibil_path = os.path.join(dataset_dir, "External_Cibil_Dataset.xlsx")
int_bank_path = os.path.join(dataset_dir, "Internal_Bank_Dataset.xlsx")
unseen_path = os.path.join(dataset_dir, "Unseen_Dataset.xlsx")

df_cibil = pd.read_excel(ext_cibil_path)
df_bank = pd.read_excel(int_bank_path)
df_unseen = pd.read_excel(unseen_path)

# ---------------------------------------------------------------------------
# 2. Preprocessing & Data Cleaning
# ---------------------------------------------------------------------------
# Replace missing value placeholders (-99999) with NaN
df_cibil.replace(-99999, np.nan, inplace=True)
df_bank.replace(-99999, np.nan, inplace=True)
df_unseen.replace(-99999, np.nan, inplace=True)

# Drop columns with > 20% missing values in CIBIL dataset
null_threshold = 0.20
cols_to_drop_cibil = df_cibil.columns[df_cibil.isnull().mean() > null_threshold]
df_cibil.drop(columns=cols_to_drop_cibil, inplace=True)

# Merge internal bank data and external CIBIL data on key column 'PROSPECTID'
df_merged = pd.merge(df_bank, df_cibil, on="PROSPECTID", how="inner")

# Drop remaining rows with missing values
df_cleaned = df_merged.dropna().copy()

# ---------------------------------------------------------------------------
# 3. Feature Selection (Chi-Square & VIF)
# ---------------------------------------------------------------------------
target_col = "Approved_Flag"
categorical_cols = df_cleaned.select_dtypes(include=['object', 'category']).columns.tolist()
if "PROSPECTID" in categorical_cols:
    categorical_cols.remove("PROSPECTID")
if target_col in categorical_cols:
    categorical_cols.remove(target_col)

# Chi-Square Test for Categorical Features
selected_cat_cols = []
for col in categorical_cols:
    contingency_table = pd.crosstab(df_cleaned[col], df_cleaned[target_col])
    chi2, p, dof, _ = chi2_contingency(contingency_table)
    if p < 0.05:
        selected_cat_cols.append(col)

# Numerical Features & Variance Inflation Factor (VIF)
numerical_cols = df_cleaned.select_dtypes(include=[np.number]).columns.tolist()

def calculate_vif(df_num):
    vif_values = []
    values = df_num.to_numpy(dtype=float)

    for feature_index in range(values.shape[1]):
        target_values = values[:, feature_index]
        other_values = np.delete(values, feature_index, axis=1)

        if other_values.shape[1] == 0:
            vif_values.append(1.0)
            continue

        design_matrix = np.column_stack(
            [np.ones(len(target_values)), other_values]
        )
        coefficients, _, _, _ = np.linalg.lstsq(
            design_matrix, target_values, rcond=None
        )
        predicted_values = design_matrix @ coefficients
        residual_sum_squares = np.sum((target_values - predicted_values) ** 2)
        total_sum_squares = np.sum(
            (target_values - target_values.mean()) ** 2
        )

        if total_sum_squares == 0:
            vif_values.append(np.inf)
            continue

        r_squared = 1 - residual_sum_squares / total_sum_squares
        vif_values.append(1 / max(1 - r_squared, np.finfo(float).eps))

    return pd.DataFrame({"feature": df_num.columns, "VIF": vif_values})

num_df = df_cleaned[numerical_cols].copy()
while True:
    vif_df = calculate_vif(num_df)
    max_vif = vif_df['VIF'].max()
    if max_vif > 6 and len(num_df.columns) > 1:
        max_feature = vif_df.loc[vif_df['VIF'] == max_vif, 'feature'].values[0]
        num_df.drop(columns=[max_feature], inplace=True)
    else:
        break

selected_num_cols = num_df.columns.tolist()
final_features = selected_num_cols + selected_cat_cols

# ---------------------------------------------------------------------------
# 4. Feature Encoding & Train-Test Split
# ---------------------------------------------------------------------------
X = df_cleaned[final_features].copy()
y = df_cleaned[target_col].copy()

# One-Hot Encoding
X_encoded = pd.get_dummies(X, columns=selected_cat_cols, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.2, random_state=42, stratify=y
)

# Feature Scaling (required for Logistic Regression convergence)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ---------------------------------------------------------------------------
# 5. Model Training & Comparison
# ---------------------------------------------------------------------------
models = {
    "Logistic Regression": (
        LogisticRegression(max_iter=1000, class_weight='balanced', random_state=42),
        True  # requires scaled features
    ),
    "Decision Tree": (
        DecisionTreeClassifier(max_depth=5, class_weight='balanced', random_state=42),
        False # tree models don't require feature scaling
    ),
    "Random Forest": (
        RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42, n_jobs=-1),
        False
    )
}

results = {}
best_model = None
best_model_name = ""
best_f1 = -1

print("=== Model Performance Comparison ===")
for name, (model, requires_scaling) in models.items():
    train_x = X_train_scaled if requires_scaling else X_train
    test_x = X_test_scaled if requires_scaling else X_test
    
    model.fit(train_x, y_train)
    preds = model.predict(test_x)
    
    acc = accuracy_score(y_test, preds)
    f1 = f1_score(y_test, preds, average='macro')
    results[name] = {"Accuracy": acc, "F1-Score": f1}
    
    print(f"\n--- {name} ---")
    print(f"Accuracy: {acc:.4f} | Macro F1-Score: {f1:.4f}")
    print(classification_report(y_test, preds))
    
    if f1 > best_f1:
        best_f1 = f1
        best_model = model
        best_model_name = name

print(f"\nSelected Best Model: {best_model_name} (F1-Score: {best_f1:.4f})")

# ---------------------------------------------------------------------------
# 6. Save Feature Importance / Coefficient Plot
# ---------------------------------------------------------------------------
plt.figure(figsize=(10, 6))

if hasattr(best_model, "feature_importances_"):
    importances = best_model.feature_importances_
    indices = np.argsort(importances)[::-1][:15]
    plt.title(f"Top 15 Feature Importances ({best_model_name})")
    plt.plot(range(len(indices)), importances[indices], marker='o', color="#6366f1", linestyle='-')
    plt.xticks(range(len(indices)), [X_encoded.columns[i] for i in indices], rotation=45, ha='right')
    plt.ylabel("Relative Importance")
elif hasattr(best_model, "coef_"):
    # Average absolute magnitude across classes for multi-class logistic regression
    coef_magnitude = np.abs(best_model.coef_).mean(axis=0)
    indices = np.argsort(coef_magnitude)[::-1][:15]
    plt.title(f"Top 15 Absolute Coefficients ({best_model_name})")
    plt.plot(range(len(indices)), coef_magnitude[indices], marker='o', color="#6366f1", linestyle='-')
    plt.xticks(range(len(indices)), [X_encoded.columns[i] for i in indices], rotation=45, ha='right')
    plt.ylabel("Absolute Coefficient Magnitude")

plt.tight_layout()
plt.savefig("feature_importance.png", dpi=300)
plt.close()
print("Saved feature feature importance chart to 'feature_importance.png'.")

# ---------------------------------------------------------------------------
# 7. Unseen Dataset Inference & Export
# ---------------------------------------------------------------------------
df_unseen_processed = df_unseen.copy()
X_unseen = df_unseen_processed[[col for col in final_features if col in df_unseen_processed.columns]].copy()

for col in X_unseen.select_dtypes(include=[np.number]).columns:
    X_unseen[col].fillna(df_cleaned[col].median(), inplace=True)

X_unseen_encoded = pd.get_dummies(X_unseen, columns=selected_cat_cols, drop_first=True)
X_unseen_aligned = X_unseen_encoded.reindex(columns=X_encoded.columns, fill_value=0)

# Apply scaling if the winning model is Logistic Regression
if models[best_model_name][1]:
    X_unseen_input = scaler.transform(X_unseen_aligned)
else:
    X_unseen_input = X_unseen_aligned

predictions = best_model.predict(X_unseen_input)
probabilities = best_model.predict_proba(X_unseen_input).max(axis=1)

df_unseen_results = df_unseen.copy()
df_unseen_results['Predicted_Approved_Flag'] = predictions
df_unseen_results['Confidence_Score'] = np.round(probabilities, 4)

output_path = "Unseen_Dataset_Predictions.xlsx"
df_unseen_results.to_excel(output_path, index=False)
print(f"Batch predictions saved successfully to '{output_path}'.")