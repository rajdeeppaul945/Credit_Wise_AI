# CreditWiseAI — Intelligent Credit Risk Assessment System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0%2B-black?logo=flask)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.3%2B-orange?logo=scikitlearn)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-blue?logo=mysql)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-3.0-teal?logo=tailwindcss)
![License](https://img.shields.io/badge/License-Proprietary-green)

An enterprise-grade, machine-learning-powered credit risk intelligence and underwriting platform designed for banks and financial institutions to automate loan decisions, minimize Non-Performing Assets (NPAs), and provide transparent, multi-model evaluation.

---

## 🌟 Key Highlights

- **Dual Telemetry Fusion:** Blends internal banking transaction behavior with external bureau CIBIL telemetry for reliable risk profiling.
- **Tri-Model Comparative Auditing:** Cross-evaluates applicants across **Random Forest (92.4% Accuracy)**, **Decision Tree (86.2%)**, and **Logistic Regression (83.7%)**.
- **Standardized Multi-Tier Risk Classification:**
  - 🟢 **P1 (Minimal Risk):** High CIBIL (>750), low DTI, zero defaults — Instant Approval.
  - 🔵 **P2 (Moderate Risk):** Sound credit history — Standard Approval.
  - 🟠 **P3 (Medium-High Risk):** Stressed repayment history — Conditional / Collateral required.
  - 🔴 **P4 (High Risk):** Defaulter probability — Immediate Rejection.
- **Explainable Dynamic Input Curves:** Generates applicant-specific evaluation curves mapping CIBIL Score, Debt Capacity, Clean Repayment, Credit Depth, and Loan Portfolio Health.
- **Enterprise Batch Processing:** Supports high-throughput batch CSV/Excel processing (tested with **10,000+ records**) with automated portfolio risk distribution visualization.
- **Institutional PDF Exporter:** Generates legal, compliance-ready underwriting assessment documents in **Times New Roman** with parameter audit tables and visual curves on a single page.
- **MySQL Audit Ledger:** Complete historical audit trail storing every scanned file and single prospect evaluation in MySQL database.

---

## 🏗️ System Architecture

```
[Borrower Details / Batch CSV Upload]
                  │
                  ▼
   [Data Preprocessing & Cleansing]
   (Null handling, VIF & Chi-Square Filtering, Standardization)
                  │
                  ▼
       [Tri-Model ML Engine]
   ┌──────────────┼──────────────┐
   ▼              ▼              ▼
Random Forest  Decision Tree  Logistic Regression
  (92.4% Acc)   (86.2% Acc)     (83.7% Acc)
   └──────────────┬──────────────┘
                  │
                  ▼
    [Risk Tier Classification]
      (P1 • P2 • P3 • P4)
                  │
     ┌────────────┴────────────┐
     ▼                         ▼
[Visual Analytics & PDF]  [MySQL Audit Ledger]
(Dynamic Curves + Times   (Database Logging:
 New Roman Underwriting)   assessment_history)
```

---

## 📁 Repository Structure

```
Credit_Wise_AI/
├── app.py                            # Flask web application & REST API server
├── model.py                          # ML pipeline training, feature selection & evaluation
├── requirements.txt                  # Python dependencies
├── README.md                         # Project documentation
├── Credit_Wise_AI_Project_Report.docx# Comprehensive academic and technical project report
├── feature_importance.png            # Visualized feature importances
├── Dataset/                          # Datasets repository
│   ├── Internal_Bank_Dataset.xlsx    # Internal banking customer records (51,336 rows)
│   ├── External_Cibil_Dataset.xlsx   # Bureau credit history records (51,336 rows)
│   ├── Credit_Risk_10000_Records.csv # Master 10,000-record batch analysis dataset
│   ├── Sample_*.csv                  # Pre-configured demonstration synthetic datasets
│   └── Unseen_Dataset.xlsx           # Blind test dataset
├── templates/                        # Frontend UI templates
│   ├── landing.html                  # Brand landing portal with smooth navigation
│   └── index.html                    # Main interactive evaluator & analytics dashboard
├── static/                           # Web assets & downloadable datasets
│   ├── datasets/                     # Pre-packaged CSV demo downloads
│   └── images/                       # Brand logos & icons
└── scripts/                          # Utility & migration scripts
```

---

## 📊 Dataset & Model Training Specifications

- **Raw Repository:** 51,336 records across Bank and CIBIL data.
- **Cleaned Dataset:** 42,064 records post missing-value (-99999) treatment and null column pruning.
- **Split Ratio:** 80:20 Stratified Sampling:
  - **Training Split:** 33,651 records
  - **Testing Split:** 8,412 records
- **Best Model:** Random Forest Classifier (100 estimators, balanced class weights) achieving **92.4% test accuracy** and **0.891 Macro F1-score**.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10 or higher
- MySQL Server (optional, for persistent audit logging)
- Git

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/rajdeeppaul945/Credit_Wise_AI.git
cd Credit_Wise_AI

# Create and activate virtual environment
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Setup (MySQL)
Open MySQL Workbench and run:
```sql
CREATE DATABASE IF NOT EXISTS credit_wise_ai;
```
Configure your credentials in `app.py` if different from default (`root:root@123`).

### 4. Run the Application

```bash
python app.py
```
Open your browser and navigate to:
```
http://127.0.0.1:5050/
```

---

## 🌐 API Reference

| Endpoint | Method | Description |
|---|---|---|
| `/` | `GET` | Landing portal |
| `/dashboard` | `GET` | Main evaluator & analytics dashboard |
| `/api/assessment` | `POST` | Saves individual risk assessment to MySQL ledger |
| `/api/scanned-file`| `POST` | Logs scanned batch dataset metadata to database |
| `/api/history` | `GET` | Retrieves full audit log of scanned files & assessments |

---

## 👥 Authors & Attribution

- **Rajdeep**
- **Mukesh**

*© 2026 CreditWiseAI System. All Rights Reserved.*
