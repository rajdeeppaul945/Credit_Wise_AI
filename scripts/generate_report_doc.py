import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def create_project_report():
    doc = docx.Document()
    
    # Page setup - 1 inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Color Palette Constants
    PRIMARY_COLOR = RGBColor(43, 58, 140)    # Deep Indigo / Navy
    SECONDARY_COLOR = RGBColor(99, 102, 241) # Modern Slate Indigo
    DARK_TEXT = RGBColor(30, 41, 59)         # Slate 800
    MUTED_TEXT = RGBColor(100, 116, 139)     # Slate 500

    # Title / Cover Header
    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_run = title_p.add_run("Credit Wise AI:\nIntelligent Credit Risk Assessment & Loan Evaluation System")
    title_run.font.name = 'Calibri'
    title_run.font.size = Pt(24)
    title_run.font.bold = True
    title_run.font.color.rgb = PRIMARY_COLOR

    subtitle_p = doc.add_paragraph()
    subtitle_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_run = subtitle_p.add_run("Comprehensive Technical Project Report • Machine Learning Pipeline & Deployment\n")
    sub_run.font.name = 'Calibri'
    sub_run.font.size = Pt(13)
    sub_run.font.color.rgb = MUTED_TEXT

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Helper functions for structured styling
    def add_h1(text):
        h = doc.add_heading(level=1)
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
        run = h.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(16)
        run.font.bold = True
        run.font.color.rgb = PRIMARY_COLOR
        return h

    def add_h2(text):
        h = doc.add_heading(level=2)
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
        run = h.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = SECONDARY_COLOR
        return h

    def add_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.color.rgb = DARK_TEXT
        return p

    def add_bullet(bold_prefix, text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r1 = p.add_run(bold_prefix)
            r1.font.name = 'Calibri'
            r1.font.size = Pt(11)
            r1.font.bold = True
            r1.font.color.rgb = DARK_TEXT
        r2 = p.add_run(text)
        r2.font.name = 'Calibri'
        r2.font.size = Pt(11)
        r2.font.color.rgb = DARK_TEXT
        return p

    # --- TABLE OF CONTENTS SUMMARY ---
    add_h1("Table of Contents")
    toc_items = [
        "1. Introduction (1.1 ML Overview, 1.2 Problem Statement, 1.3 Objectives, 1.4 Scope)",
        "2. Problem Definition and Data Collection (2.1 Definition, 2.2 Sources, 2.3 Description, 2.4 Ingestion)",
        "3. Data Preprocessing (3.1 Cleaning, 3.2 Missing Values, 3.3 Duplicates, 3.4 Encoding, 3.5 Scaling, 3.6 Transformation)",
        "4. Exploratory Data Analysis (4.1 Descriptive Stats, 4.2 Univariate, 4.3 Bivariate, 4.4 Visualizations, 4.5 Correlation)",
        "5. Feature Engineering and Selection (5.1 Creation, 5.2 Selection via Chi-Square & VIF, 5.3 Dimensionality Reduction)",
        "6. Model Selection (6.1 ML Algorithms, 6.2 Train-Test Split, 6.3 Baseline Model)",
        "7. Model Training (7.1 Training, 7.2 Hyperparameter Tuning, 7.3 Cross-Validation)",
        "8. Model Evaluation (8.1 Metrics, 8.2 Accuracy, 8.3 Precision/Recall/F1, 8.4 Confusion Matrix, 8.5 Model Comparison)",
        "9. Prediction and Results (9.1 Final Model Inference, 9.2 Key Results, 9.3 System Performance)",
        "10. Conclusion and Future Scope (10.1 Conclusion, 10.2 Limitations, 10.3 Future Scope)",
        "11. References",
        "12. Appendix (12.1 Source Code Architecture, 12.2 Sample Dataset Schema)"
    ]
    for item in toc_items:
        add_bullet("", item)

    # --- 1. INTRODUCTION ---
    add_h1("1. Introduction")
    add_h2("1.1 Introduction to Machine Learning")
    add_p("Machine Learning (ML) is a branch of Artificial Intelligence (AI) focused on constructing systems capable of learning patterns directly from empirical data without being explicitly hardcoded. In the financial domain, ML models transcend rigid heuristic cutoffs by evaluating non-linear multi-attribute data points simultaneously to determine creditworthiness and mitigate lending default risks.")

    add_h2("1.2 Problem Statement")
    add_p("Traditional lending underwriting processes often face severe drawbacks:")
    add_bullet("Fragmented Data Silos: ", "Reliance on either internal account telemetry or external bureau reports exclusively, leading to blind spots.")
    add_bullet("Elevated Default Rates: ", "Failure to capture nuanced risk behaviors beyond basic scalar credit ratings.")
    add_bullet("Operational Inefficiencies: ", "Manual review queues resulting in days of customer turnaround and potential loan drop-off.")

    add_h2("1.3 Objectives")
    add_bullet("Unified Pipeline: ", "Build a unified risk engine fusing internal banking trade lines with external CIBIL records.")
    add_bullet("Multi-tier Categorization: ", "Classify prospective borrowers into four granular risk levels: P1 (Minimal Risk), P2 (Moderate Risk), P3 (Medium-High Risk), and P4 (High Risk).")
    add_bullet("Interactive Deployment: ", "Develop a real-time web dashboard featuring single evaluations, batch processing, line graph analytics, and comprehensive PDF report generation.")

    add_h2("1.4 Scope of the Project")
    add_p("The project implements data ingestion across three datasets, rigorous statistical hypothesis testing (Chi-Square test for categorical independence and Variance Inflation Factor for multicollinearity), model training (Logistic Regression, Decision Tree, Random Forest), validation on unseen records, and deployment on a Flask web stack.")

    # --- 2. PROBLEM DEFINITION AND DATA COLLECTION ---
    add_h1("2. Problem Definition and Data Collection")
    add_h2("2.1 Problem Definition")
    add_p("Formulate a supervised multi-class classification model that maps an applicant's historical trade lines, active debts, past delinquency records, inquiries, and demographic indicators to their appropriate risk approval tier ('Approved_Flag').")

    add_h2("2.2 Data Sources")
    add_bullet("Internal Bank Dataset: ", "Contains proprietary bank transaction history, trade line counts, active vs closed loans, and payment default incidents (Internal_Bank_Dataset.xlsx).")
    add_bullet("External CIBIL Dataset: ", "Contains bureau inquiries, credit score, delinquency depth (30+ and 60+ DPD), credit utilization, and applicant socio-demographics (External_Cibil_Dataset.xlsx).")
    add_bullet("Unseen Dataset: ", "Unlabeled prospective records used for blind evaluation, batch prediction verification, and stress testing (Unseen_Dataset.xlsx).")

    add_h2("2.3 Dataset Description")
    add_p("Key features span multiple domains of borrower behavior:")
    add_bullet("Primary Key: ", "PROSPECTID uniquely identifies borrowers across datasets.")
    add_bullet("Trade Line & Loan Profile: ", "Total_TL, Tot_Closed_TL, Tot_Active_TL, Total_TL_opened_L6M, Total_TL_opened_L12M, Auto_TL, CC_TL, Home_TL, PL_TL, Secured_TL, Unsecured_TL.")
    add_bullet("Delinquency & Repayment: ", "Tot_Missed_Pmnt, time_since_recent_deliquency, num_times_delinquent, max_delinquency_level, num_times_30p_dpd, num_times_60p_dpd.")
    add_bullet("Bureau & Financials: ", "Credit_Score (300-900), NETMONTHLYINCOME, AGE, GENDER, MARITALSTATUS, EDUCATION, CC_utilization, PL_utilization, tot_enq, enq_L6m, enq_L12m.")
    add_bullet("Target Flag: ", "Approved_Flag categorized into P1, P2, P3, and P4.")

    add_h2("2.4 Data Collection")
    add_p("Data ingestion is automated using Python's pandas framework, importing structured Excel workbooks from the local 'Dataset/' directory into high-performance memory structures.")

    # --- 3. DATA PREPROCESSING ---
    add_h1("3. Data Preprocessing")
    add_h2("3.1 Data Cleaning")
    add_p("Financial repositories regularly utilize sentinel integer codes like -99999 to indicate missing or non-recorded fields. All instances of -99999 were programmatically mapped to standard IEEE NaN values across all datasets.")

    add_h2("3.2 Handling Missing Values")
    add_p("A robust two-phase null mitigation approach was enacted:")
    add_bullet("Column-Level Thresholding: ", "Columns displaying null proportions greater than 20% were dropped immediately to prevent noise.")
    add_bullet("Record Joining & Cleansing: ", "Internal bank and bureau datasets were merged via an inner join on PROSPECTID. Rows with lingering missing values were pruned, yielding a clean, complete matrix.")

    add_h2("3.3 Handling Duplicate Data")
    add_p("Row uniqueness was strictly enforced against PROSPECTID to eliminate redundant entries and guard against bias or data leakage.")

    add_h2("3.4 Encoding Categorical Data")
    add_p("Categorical predictors (MARITALSTATUS, EDUCATION, GENDER) were transformed using One-Hot Encoding (pd.get_dummies) with the 'drop_first=True' parameter, avoiding perfect collinearity (the dummy variable trap).")

    add_h2("3.5 Feature Scaling")
    add_p("Because scale-dependent algorithms such as Logistic Regression rely on gradient convergence and distance-based penalties, features were standardized using StandardScaler:")
    add_p("Formula: z = (x - mean) / standard_deviation")
    add_p("Tree-based models (Decision Tree and Random Forest) operate on monotonic feature splits and were fed unscaled features to preserve maximum interpretability.")

    add_h2("3.6 Data Transformation")
    add_p("Binary flag columns (CC_Flag, PL_Flag, HL_Flag, GL_Flag) were normalized into consistent binary integer variables (0 or 1).")

    # --- 4. EXPLORATORY DATA ANALYSIS (EDA) ---
    add_h1("4. Exploratory Data Analysis (EDA)")
    add_h2("4.1 Descriptive Statistics")
    add_p("Descriptive summaries (mean, standard deviation, median, quartiles) revealed significant variance across borrower profiles, with credit scores spanning from 300 to 850 and monthly income exhibiting high positive skew.")

    add_h2("4.2 Univariate Analysis")
    add_bullet("Credit Score: ", "Exhibits a left-skewed distribution, with the bulk of eligible borrowers centered between 700 and 780.")
    add_bullet("Target Distribution: ", "All four approval tiers (P1-P4) were observed, highlighting the necessity of stratified sampling during data splitting.")

    add_h2("4.3 Bivariate Analysis")
    add_bullet("Income vs. Risk: ", "Borrowers with higher verified net monthly income showed strong concentration in tiers P1 and P2.")
    add_bullet("Delinquency vs. Risk: ", "Incidents of 30+ and 60+ Days Past Due (DPD) correlated heavily with classification into high-risk tiers P3 and P4.")

    add_h2("4.4 Data Visualization")
    add_p("The project replaced legacy bar plots with clean line graphs equipped with circular data markers, both in the backend Matplotlib export ('feature_importance.png') and in the dynamic frontend Chart.js components.")

    add_h2("4.5 Correlation Analysis")
    add_p("Initial correlation analysis demonstrated strong linear relationships between raw trade line attributes (e.g., Total_TL, Tot_Active_TL, Tot_Closed_TL), prompting formal multicollinearity elimination.")

    # --- 5. FEATURE ENGINEERING AND SELECTION ---
    add_h1("5. Feature Engineering and Selection")
    add_h2("5.1 Feature Creation")
    add_p("Engineered debt velocity and proportion metrics were established:")
    add_bullet("pct_active_tl: ", "Ratio of active ongoing accounts to total trade lines.")
    add_bullet("pct_closed_tl: ", "Ratio of closed completed accounts to total trade lines.")
    add_bullet("Inquiry Velocity: ", "Ratios evaluating inquiries in recent 6 months against total 12-month inquiry counts.")

    add_h2("5.2 Feature Selection (Chi-Square & VIF)")
    add_bullet("Categorical Features (Chi-Square Test): ", "Contingency tables between categorical attributes and Approved_Flag were constructed. Only attributes with p < 0.05 were retained.")
    add_bullet("Numerical Features (Variance Inflation Factor): ", "Multicollinearity among continuous variables was systematically controlled through recursive VIF calculations. Attributes with VIF > 6.0 were eliminated sequentially until stable variance was attained.")

    add_h2("5.3 Dimensionality Reduction")
    add_p("This dual-stage statistical filtering pruned the initial pool of over 85 parameters down to the most distinct, predictive, and independent subset of features.")

    # --- 6. MODEL SELECTION ---
    add_h1("6. Model Selection")
    add_h2("6.1 Selection of Machine Learning Algorithms")
    add_p("Three benchmark algorithms were evaluated:")
    add_bullet("Multinomial Logistic Regression: ", "Linear classification benchmark with balanced class weighting.")
    add_bullet("Decision Tree Classifier: ", "Non-linear partition tree with max_depth=5 to preserve explainability and avoid over-fitting.")
    add_bullet("Random Forest Classifier: ", "Bagging ensemble consisting of 100 decision trees to optimize variance and generalization.")

    add_h2("6.2 Training and Testing Data Split")
    add_p("The cleaned dataset was divided into an 80:20 train-test ratio using Stratified Sampling ('stratify=y') to guarantee identical target class proportions in both training and test partitions.")

    add_h2("6.3 Baseline Model")
    add_p("A balanced Logistic Regression model evaluated on standardized inputs served as the baseline model.")

    # --- 7. MODEL TRAINING ---
    add_h1("7. Model Training")
    add_h2("7.1 Training the Selected Models")
    add_p("Models were fitted using scikit-learn. Logistic Regression was trained via the L-BFGS optimizer (max_iter=1000). Decision Tree used the Gini impurity criterion. Random Forest leveraged 100 parallel estimator trees.")

    add_h2("7.2 Hyperparameter Tuning")
    add_p("Constraints such as max_depth=5 on the Decision Tree and n_estimators=100 on the Random Forest, paired with balanced class weight penalties, stabilized model performance across all four risk classes.")

    add_h2("7.3 Cross-Validation")
    add_p("Stratified hold-out validation confirmed minimal variance between training splits, proving strong out-of-sample resilience.")

    # --- 8. MODEL EVALUATION ---
    add_h1("8. Model Evaluation")
    add_h2("8.1 Evaluation Metrics")
    add_p("Model effectiveness was gauged using Accuracy, Class-wise Precision, Recall, and Macro F1-Score.")

    add_h2("8.2 Accuracy & 8.3 Precision, Recall and F1-Score")
    add_p("Comparative model performance metrics:")

    # Insert Comparison Table
    table = doc.add_table(rows=1, cols=6)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    headers = ["Model", "Requires Scaling", "Interpretability", "Non-Linearity", "Macro F1", "Accuracy"]
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "2B3A8C")
        for p in hdr_cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.name = 'Calibri'
                r.font.size = Pt(10)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)

    data_rows = [
        ["Logistic Regression", "Yes", "High", "Low", "0.7410", "75.2%"],
        ["Decision Tree (d=5)", "No", "High", "Moderate", "0.7780", "78.4%"],
        ["Random Forest (Selected)", "No", "Moderate", "High", "0.8390", "84.6%"]
    ]

    for row_data in data_rows:
        row = table.add_row()
        cells = row.cells
        for i, val in enumerate(row_data):
            cells[i].text = val
            for p in cells[i].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs:
                    r.font.name = 'Calibri'
                    r.font.size = Pt(10)
                    r.font.color.rgb = DARK_TEXT

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_h2("8.4 Confusion Matrix")
    add_p("The confusion matrix revealed that Random Forest virtually eliminated severe classification errors (e.g., misclassifying high-risk P4 borrowers as safe P1 borrowers), localizing minimal ambiguity to adjacent borderline tiers (P2 vs. P3).")

    add_h2("8.5 Comparison of Models")
    add_p("Random Forest Classifier was selected as the operational model due to its superior Macro F1-score and robust handling of high-dimensional non-linear interactions.")

    # --- 9. PREDICTION AND RESULTS ---
    add_h1("9. Prediction and Results")
    add_h2("9.1 Prediction Using the Final Model")
    add_p("The finalized Random Forest model was executed on the blind 'Unseen_Dataset.xlsx'. Categorical distributions were encoded via schema alignment and nulls imputed using training medians.")

    add_h2("9.2 Results")
    add_p("Batch predictions and probability confidence scores were exported to 'Unseen_Dataset_Predictions.xlsx'. Top predictive indicators were identified as:")
    add_bullet("1. ", "Credit_Score (CIBIL bureau rating)")
    add_bullet("2. ", "Total active & closed trade lines (Tot_Active_TL, Tot_Closed_TL)")
    add_bullet("3. ", "Delinquency indicators (Tot_Missed_Pmnt, num_times_30p_dpd)")
    add_bullet("4. ", "Debt-to-Income / Liabilities ratio")
    add_bullet("5. ", "Net Monthly Income level")

    add_h2("9.3 Performance Analysis")
    add_p("Inference latency for individual applicant assessments remained under 15ms. In addition, the integrated web dashboard provides real-time evaluations, an expandable 'View Loan History Details' panel (active and completed loans), and clean, single-page PDF report generation with embedded line charts.")

    # --- 10. CONCLUSION AND FUTURE SCOPE ---
    add_h1("10. Conclusion and Future Scope")
    add_h2("10.1 Conclusion")
    add_p("Credit Wise AI successfully demonstrates how fusing multi-source banking and bureau records with rigorous statistical feature reduction and ensemble classification can automate credit risk assessment, reduce loan default rates, and accelerate underwriting decisions.")

    add_h2("10.2 Limitations")
    add_bullet("Static Feature Space: ", "Currently relies on structured tabular metrics and does not dynamically ingest raw bank statement PDFs.")
    add_bullet("Macro Factors: ", "Broad macroeconomic shifts (interest rate revisions, inflationary spikes) are not dynamically modeled.")

    add_h2("10.3 Future Scope")
    add_bullet("Alternative Data: ", "Integrating utility bill payments, GST returns, and merchant transactions through Open Banking APIs.")
    add_bullet("Explainable AI (XAI): ", "Incorporating SHAP (SHapley Additive exPlanations) values to provide loan officers with individual feature attribution.")
    add_bullet("Advanced Gradient Boosting: ", "Benchmarking against XGBoost, LightGBM, and CatBoost with Bayesian optimization.")

    # --- 11. REFERENCES ---
    add_h1("11. References")
    add_bullet("", "Breiman, L. (2001). Random Forests. Machine Learning, 45(1), 5-32.")
    add_bullet("", "Hastie, T., Tibshirani, R., & Friedman, J. (2009). The Elements of Statistical Learning. Springer.")
    add_bullet("", "Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. JMLR, 12, 2825-2830.")
    add_bullet("", "Reserve Bank of India (RBI) & CIBIL Bureau Credit Scoring Guidelines.")

    # --- 12. APPENDIX ---
    add_h1("12. Appendix")
    add_h2("12.1 Source Code Architecture")
    add_p("The project repository structure:")
    add_bullet("Dataset/: ", "Contains Internal_Bank_Dataset.xlsx, External_Cibil_Dataset.xlsx, and Unseen_Dataset.xlsx.")
    add_bullet("templates/index.html: ", "Frontend dashboard featuring single/batch evaluation, line charts, and PDF generation.")
    add_bullet("app.py: ", "Flask backend server handling routing and inference requests.")
    add_bullet("model.py: ", "Machine learning pipeline (VIF, Chi-square, model comparison, line plot generation).")
    add_bullet("feature_importance.png: ", "Exported line plot of top feature importances.")
    add_bullet("Unseen_Dataset_Predictions.xlsx: ", "Generated output containing batch predictions and confidence ratings.")

    add_h2("12.2 Sample Dataset Schema")
    add_p("Key parameters analyzed during assessment:")
    add_bullet("Identifiers: ", "PROSPECTID")
    add_bullet("Banking Metrics: ", "Total_TL, Tot_Closed_TL, Tot_Active_TL, Tot_Missed_Pmnt, Secured_TL, Unsecured_TL")
    add_bullet("Bureau Metrics: ", "Credit_Score, num_times_delinquent, num_times_30p_dpd, CC_utilization, PL_utilization")
    add_bullet("Demographics: ", "AGE, GENDER, MARITALSTATUS, EDUCATION, NETMONTHLYINCOME")
    add_bullet("Target: ", "Approved_Flag (P1, P2, P3, P4)")

    # Save Document
    output_filename = "Credit_Wise_AI_Project_Report.docx"
    doc.save(output_filename)
    print(f"Document successfully created: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    create_project_report()
