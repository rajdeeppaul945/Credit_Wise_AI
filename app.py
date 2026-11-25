import os
from flask import Flask, render_template, request, jsonify
import mysql.connector

app = Flask(__name__)

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root@123',
    'database': 'credit_wise_ai'
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/dashboard')
def dashboard():
    return render_template('index.html')

# API: Save a single assessment to MySQL
@app.route('/api/assessment', methods=['POST'])
def save_assessment():
    try:
        data = request.get_json()
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            INSERT INTO assessment_history 
            (prospect_id, income_level, loan_amount, dti_ratio, completed_loans, ongoing_loans,
             cibil_score, delinquencies, credit_age, emp_type, selected_model, risk_category, confidence)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        values = (
            data.get('prospectId', 'PROSPECT_UNKNOWN'),
            data.get('incomeLevel', 'MEDIUM'),
            float(data.get('loanAmount', 0)),
            float(data.get('dtiRatio', 0)),
            int(data.get('closedLoans', 0)),
            int(data.get('activeLoans', 0)),
            int(data.get('cibilScore', 700)),
            int(data.get('delinquencies', 0)),
            int(data.get('creditAge', 1)),
            data.get('empType', 'SALARIED'),
            data.get('modelLabel', 'RandomForestClassifier'),
            data.get('riskCategory', 'P1 - Minimal Risk'),
            data.get('confidence', '90%')
        )

        cursor.execute(query, values)
        conn.commit()
        inserted_id = cursor.lastrowid
        cursor.close()
        conn.close()

        return jsonify({'status': 'success', 'message': 'Assessment saved to database', 'id': inserted_id}), 201
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# API: Log a batch scanned file
@app.route('/api/scanned-file', methods=['POST'])
def save_scanned_file():
    try:
        data = request.get_json()
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            INSERT INTO scanned_files_history 
            (file_name, total_records, approved_p1_count, approved_p2_count, review_p3_count, rejected_p4_count, scan_status)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (
            data.get('fileName', 'uploaded_file.csv'),
            int(data.get('totalRecords', 0)),
            int(data.get('p1Count', 0)),
            int(data.get('p2Count', 0)),
            int(data.get('p3Count', 0)),
            int(data.get('p4Count', 0)),
            data.get('status', 'Completed')
        )

        cursor.execute(query, values)
        conn.commit()
        inserted_id = cursor.lastrowid
        cursor.close()
        conn.close()

        return jsonify({'status': 'success', 'message': 'Scanned file recorded in database', 'id': inserted_id}), 201
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# API: Fetch all history (Single assessments & Scanned files)
@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, prospect_id, income_level, loan_amount, dti_ratio,
                   completed_loans, ongoing_loans, cibil_score, delinquencies,
                   credit_age, emp_type, selected_model, risk_category, confidence,
                   DATE_FORMAT(created_at, '%Y-%m-%d %H:%i') as created_at
            FROM assessment_history
            ORDER BY id DESC
            LIMIT 50
        """)
        assessments = cursor.fetchall()

        cursor.execute("""
            SELECT id, file_name, total_records, approved_p1_count, approved_p2_count,
                   review_p3_count, rejected_p4_count, scan_status,
                   DATE_FORMAT(created_at, '%Y-%m-%d %H:%i') as created_at
            FROM scanned_files_history
            ORDER BY id DESC
            LIMIT 50
        """)
        scanned_files = cursor.fetchall()

        cursor.close()
        conn.close()

        return jsonify({
            'status': 'success',
            'assessments': assessments,
            'scanned_files': scanned_files
        }), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5050))
    app.run(debug=True, port=port)
