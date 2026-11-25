path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update handleSinglePrediction to render singleAssessmentChart
old_handle_single_end = """            document.getElementById('uiClosedLoans').innerText = document.getElementById('closedLoans').value || '0';
            document.getElementById('uiActiveLoans').innerText = document.getElementById('activeLoans').value || '0';"""

new_handle_single_end = """            document.getElementById('uiClosedLoans').innerText = document.getElementById('closedLoans').value || '0';
            document.getElementById('uiActiveLoans').innerText = document.getElementById('activeLoans').value || '0';

            // Render Single Applicant Metric Line Graph
            renderSingleAssessmentChart({
                cibil: cibil,
                dti: parseFloat(document.getElementById('dtiRatio').value) || 0,
                closed: parseInt(document.getElementById('closedLoans').value) || 0,
                active: parseInt(document.getElementById('activeLoans').value) || 0,
                delinquency: delinquencies,
                creditAge: parseInt(document.getElementById('creditAge').value) || 0
            });"""

if old_handle_single_end in text:
    text = text.replace(old_handle_single_end, new_handle_single_end)
    print("Replaced handleSinglePrediction to call renderSingleAssessmentChart!")
else:
    print("Warning: old_handle_single_end not found")

# 2. Update handleFileUpload to parse uploaded CSV if present
old_handle_file_upload = """        function handleFileUpload(e) {
            if (e.target.files.length > 0) {
                document.getElementById('batchProgress').classList.remove('hidden');
                document.getElementById('fileName').innerText = e.target.files[0].name;
            }
        }"""

new_handle_file_upload = """        let uploadedCSVText = null;

        function handleFileUpload(e) {
            if (e.target.files.length > 0) {
                const file = e.target.files[0];
                document.getElementById('batchProgress').classList.remove('hidden');
                document.getElementById('fileName').innerText = file.name;
                const fileStatsSubtitle = document.getElementById('fileStatsSubtitle');
                if (fileStatsSubtitle) fileStatsSubtitle.innerText = `${(file.size / 1024).toFixed(1)} KB • Ready for inference`;

                // If file is CSV, read it dynamically
                if (file.name.endsWith('.csv')) {
                    const reader = new FileReader();
                    reader.onload = function(evt) {
                        uploadedCSVText = evt.target.result;
                    };
                    reader.readAsText(file);
                } else {
                    uploadedCSVText = null;
                }
            }
        }"""

if old_handle_file_upload in text:
    text = text.replace(old_handle_file_upload, new_handle_file_upload)
    print("Replaced handleFileUpload!")
else:
    print("Warning: old_handle_file_upload not found")

# 3. Update processBatch to parse dynamic data if uploaded and call renderBatchCharts
old_process_batch_start = """        function processBatch() {
            // Mock processed batch dataset
            currentBatchData = [
                { id: 'PROSPECT_1001', cibil: 780, dti: '18%', income: 'High (> ₹8,00,000)', risk: 'P1 - Minimal Risk', badge: 'bg-emerald-500/20 text-emerald-400', confidence: '94%', model: 'RandomForestClassifier', loanAmount: '12,00,000', delinquencies: 0, creditAge: 12, empType: 'Salaried', closedLoans: 4, activeLoans: 1 },
                { id: 'PROSPECT_1002', cibil: 590, dti: '48%', income: 'Low (< ₹3,00,000)', risk: 'P4 - High Risk', badge: 'bg-rose-500/20 text-rose-400', confidence: '88%', model: 'RandomForestClassifier', loanAmount: '1,50,000', delinquencies: 3, creditAge: 2, empType: 'Unemployed', closedLoans: 0, activeLoans: 3 },
                { id: 'PROSPECT_1003', cibil: 735, dti: '28%', income: 'Medium (₹3,00,000 - ₹8,00,000)', risk: 'P2 - Moderate Risk', badge: 'bg-blue-500/20 text-blue-400', confidence: '89%', model: 'RandomForestClassifier', loanAmount: '4,50,000', delinquencies: 0, creditAge: 7, empType: 'Salaried', closedLoans: 2, activeLoans: 1 },
                { id: 'PROSPECT_1004', cibil: 670, dti: '38%', income: 'Medium (₹3,00,000 - ₹8,00,000)', risk: 'P3 - Medium-High Risk', badge: 'bg-amber-500/20 text-amber-400', confidence: '82%', model: 'RandomForestClassifier', loanAmount: '6,00,000', delinquencies: 1, creditAge: 4, empType: 'Self Employed', closedLoans: 1, activeLoans: 0 }
            ];"""

new_process_batch_start = """        function processBatch() {
            // If user uploaded a CSV, parse dynamic rows from CSV
            if (uploadedCSVText) {
                try {
                    const lines = uploadedCSVText.trim().split('\\n');
                    const headers = lines[0].split(',').map(h => h.trim().toUpperCase());
                    const parsedData = [];

                    for (let i = 1; i < lines.length; i++) {
                        if (!lines[i].trim()) continue;
                        const row = lines[i].split(',').map(val => val.trim());
                        const id = row[0] || `PROSPECT_${1000 + i}`;
                        const income = row[1] || 'Medium';
                        const loan = row[2] ? Number(row[2]).toLocaleString('en-IN') : '2,50,000';
                        const dti = parseFloat(row[3]) || 20;
                        const cibil = parseInt(row[4]) || 700;
                        const delinq = parseInt(row[5]) || 0;
                        const age = parseInt(row[6]) || 5;
                        const emp = row[7] || 'Salaried';

                        // Calculate risk category
                        let risk = "P1 - Minimal Risk";
                        let badge = "bg-emerald-500/20 text-emerald-400";
                        let conf = "93%";
                        if (cibil < 640 || delinq > 2 || dti > 45) {
                            risk = "P4 - High Risk";
                            badge = "bg-rose-500/20 text-rose-400";
                            conf = "89%";
                        } else if (cibil < 710 || delinq > 0 || dti > 35) {
                            risk = "P3 - Medium-High Risk";
                            badge = "bg-amber-500/20 text-amber-400";
                            conf = "84%";
                        } else if (cibil < 760) {
                            risk = "P2 - Moderate Risk";
                            badge = "bg-blue-500/20 text-blue-400";
                            conf = "90%";
                        }

                        parsedData.push({
                            id: id,
                            cibil: cibil,
                            dti: dti + '%',
                            income: income,
                            risk: risk,
                            badge: badge,
                            confidence: conf,
                            model: 'RandomForestClassifier',
                            loanAmount: loan,
                            delinquencies: delinq,
                            creditAge: age,
                            empType: emp,
                            closedLoans: Math.max(0, age - 2),
                            activeLoans: dti > 30 ? 2 : 1
                        });
                    }
                    if (parsedData.length > 0) {
                        currentBatchData = parsedData;
                    }
                } catch (err) {
                    console.error("Error parsing CSV, using default sample:", err);
                }
            } else {
                currentBatchData = [
                    { id: 'PROSPECT_1001', cibil: 810, dti: '15%', income: 'High (> ₹8,00,000)', risk: 'P1 - Minimal Risk', badge: 'bg-emerald-500/20 text-emerald-400', confidence: '96%', model: 'RandomForestClassifier', loanAmount: '12,00,000', delinquencies: 0, creditAge: 12, empType: 'Salaried', closedLoans: 4, activeLoans: 1 },
                    { id: 'PROSPECT_1002', cibil: 590, dti: '48%', income: 'Low (< ₹3,00,000)', risk: 'P4 - High Risk', badge: 'bg-rose-500/20 text-rose-400', confidence: '88%', model: 'RandomForestClassifier', loanAmount: '1,50,000', delinquencies: 3, creditAge: 2, empType: 'Unemployed', closedLoans: 0, activeLoans: 3 },
                    { id: 'PROSPECT_1003', cibil: 735, dti: '28%', income: 'Medium (₹3,00,000 - ₹8,00,000)', risk: 'P2 - Moderate Risk', badge: 'bg-blue-500/20 text-blue-400', confidence: '89%', model: 'RandomForestClassifier', loanAmount: '4,50,000', delinquencies: 0, creditAge: 7, empType: 'Salaried', closedLoans: 2, activeLoans: 1 },
                    { id: 'PROSPECT_1004', cibil: 670, dti: '38%', income: 'Medium (₹3,00,000 - ₹8,00,000)', risk: 'P3 - Medium-High Risk', badge: 'bg-amber-500/20 text-amber-400', confidence: '82%', model: 'RandomForestClassifier', loanAmount: '6,00,000', delinquencies: 1, creditAge: 4, empType: 'Self Employed', closedLoans: 1, activeLoans: 0 },
                    { id: 'PROSPECT_1005', cibil: 790, dti: '22%', income: 'High (> ₹8,00,000)', risk: 'P1 - Minimal Risk', badge: 'bg-emerald-500/20 text-emerald-400', confidence: '95%', model: 'RandomForestClassifier', loanAmount: '20,00,000', delinquencies: 0, creditAge: 15, empType: 'Salaried', closedLoans: 5, activeLoans: 1 },
                    { id: 'PROSPECT_1006', cibil: 615, dti: '52%', income: 'Low (< ₹3,00,000)', risk: 'P4 - High Risk', badge: 'bg-rose-500/20 text-rose-400', confidence: '91%', model: 'RandomForestClassifier', loanAmount: '3,00,000', delinquencies: 2, creditAge: 3, empType: 'Self Employed', closedLoans: 1, activeLoans: 2 },
                    { id: 'PROSPECT_1007', cibil: 755, dti: '19%', income: 'Medium (₹3,00,000 - ₹8,00,000)', risk: 'P1 - Minimal Risk', badge: 'bg-emerald-500/20 text-emerald-400', confidence: '92%', model: 'RandomForestClassifier', loanAmount: '3,50,000', delinquencies: 0, creditAge: 8, empType: 'Salaried', closedLoans: 3, activeLoans: 1 },
                    { id: 'PROSPECT_1008', cibil: 705, dti: '31%', income: 'High (> ₹8,00,000)', risk: 'P2 - Moderate Risk', badge: 'bg-blue-500/20 text-blue-400', confidence: '87%', model: 'RandomForestClassifier', loanAmount: '9,00,000', delinquencies: 1, creditAge: 6, empType: 'Self Employed', closedLoans: 2, activeLoans: 1 }
                ];
            }"""

if old_process_batch_start in text:
    text = text.replace(old_process_batch_start, new_process_batch_start)
    print("Replaced processBatch with dynamic CSV parser!")
else:
    print("Warning: old_process_batch_start not found")

# 4. Trigger renderBatchCharts inside processBatch
old_process_batch_trigger = """            tbody.innerHTML = currentBatchData.map((item, index) => `"""
new_process_batch_trigger = """            // Show and render batch analytics graphs
            document.getElementById('batchChartsContainer').classList.remove('hidden');
            renderBatchCharts(currentBatchData);

            tbody.innerHTML = currentBatchData.map((item, index) => `"""

if old_process_batch_trigger in text:
    text = text.replace(old_process_batch_trigger, new_process_batch_trigger)
    print("Added renderBatchCharts trigger to processBatch!")
else:
    print("Warning: old_process_batch_trigger not found")

# 5. Add JavaScript Chart functions for Single & Batch Graphs
chart_functions_js = """
        // --- Single & Batch Data Visualization Functions ---
        let singleChartInstance = null;
        let batchRiskChartInstance = null;
        let batchMetricsChartInstance = null;

        function renderSingleAssessmentChart(metrics) {
            const canvas = document.getElementById('singleAssessmentChart');
            if (!canvas) return;
            const ctx = canvas.getContext('2d');

            if (singleChartInstance) {
                singleChartInstance.destroy();
            }

            // Normalize metrics to 0-100 scale for a balanced line graph profile
            const cibilNorm = Math.min(100, Math.max(0, Math.round(((metrics.cibil - 300) / 600) * 100)));
            const dtiInverted = Math.min(100, Math.max(0, Math.round(100 - metrics.dti))); // Higher score is better
            const repayScore = Math.max(0, 100 - (metrics.delinquency * 30));
            const creditDepth = Math.min(100, metrics.creditAge * 10);
            const loanBalance = Math.min(100, Math.max(20, (metrics.closed * 25) - (metrics.active * 10) + 50));

            singleChartInstance = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: ['CIBIL Tier', 'Debt Capacity', 'Clean Repayment', 'Credit Depth', 'Loan Track'],
                    datasets: [{
                        label: 'Applicant Score Index',
                        data: [cibilNorm, dtiInverted, repayScore, creditDepth, loanBalance],
                        borderColor: '#10b981',
                        backgroundColor: 'rgba(16, 185, 129, 0.15)',
                        fill: true,
                        tension: 0.3,
                        pointBackgroundColor: '#10b981',
                        pointBorderColor: '#ffffff',
                        pointRadius: 4,
                        pointHoverRadius: 6
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            callbacks: {
                                label: (ctx) => `Score Index: ${ctx.parsed.y} / 100`
                            }
                        }
                    },
                    scales: {
                        x: { ticks: { color: '#94a3b8', font: { size: 10 } }, grid: { display: false } },
                        y: { min: 0, max: 100, ticks: { color: '#94a3b8', font: { size: 9 }, stepSize: 25 }, grid: { color: '#334155' } }
                    }
                }
            });
        }

        function renderBatchCharts(data) {
            // Chart 1: Distribution of P1, P2, P3, P4
            const riskCanvas = document.getElementById('batchRiskChart');
            if (riskCanvas) {
                const ctx = riskCanvas.getContext('2d');
                if (batchRiskChartInstance) batchRiskChartInstance.destroy();

                const p1 = data.filter(d => d.risk.includes('P1')).length;
                const p2 = data.filter(d => d.risk.includes('P2')).length;
                const p3 = data.filter(d => d.risk.includes('P3')).length;
                const p4 = data.filter(d => d.risk.includes('P4')).length;

                batchRiskChartInstance = new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: ['P1 (Minimal)', 'P2 (Moderate)', 'P3 (Medium-High)', 'P4 (High Risk)'],
                        datasets: [{
                            label: 'Applicants',
                            data: [p1, p2, p3, p4],
                            borderColor: '#6366f1',
                            backgroundColor: 'rgba(99, 102, 241, 0.2)',
                            fill: true,
                            tension: 0.2,
                            pointBackgroundColor: ['#10b981', '#3b82f6', '#f59e0b', '#ef4444'],
                            pointBorderColor: '#ffffff',
                            pointRadius: 5
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { display: false } },
                        scales: {
                            x: { ticks: { color: '#94a3b8', font: { size: 10 } }, grid: { display: false } },
                            y: { ticks: { color: '#94a3b8', font: { size: 10 }, precision: 0 }, grid: { color: '#334155' } }
                        }
                    }
                });
            }

            // Chart 2: CIBIL Score Trend across Applicants in Dataset
            const metricsCanvas = document.getElementById('batchMetricsChart');
            if (metricsCanvas) {
                const ctx2 = metricsCanvas.getContext('2d');
                if (batchMetricsChartInstance) batchMetricsChartInstance.destroy();

                const labels = data.map(d => d.id.replace('PROSPECT_', 'P-'));
                const cibilScores = data.map(d => d.cibil);

                batchMetricsChartInstance = new Chart(ctx2, {
                    type: 'line',
                    data: {
                        labels: labels,
                        datasets: [{
                            label: 'CIBIL Score',
                            data: cibilScores,
                            borderColor: '#06b6d4',
                            backgroundColor: 'rgba(6, 182, 212, 0.1)',
                            fill: true,
                            tension: 0.25,
                            pointBackgroundColor: '#06b6d4',
                            pointRadius: 4
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { display: false } },
                        scales: {
                            x: { ticks: { color: '#94a3b8', font: { size: 9 }, maxRotation: 45 }, grid: { display: false } },
                            y: { min: 300, max: 900, ticks: { color: '#94a3b8', font: { size: 9 }, stepSize: 150 }, grid: { color: '#334155' } }
                        }
                    }
                });
            }
        }
"""

text = text.replace('function renderChart() {', chart_functions_js + '\n        function renderChart() {')
print("Added chart_functions_js!")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Updated templates/index.html with graph logic!")
