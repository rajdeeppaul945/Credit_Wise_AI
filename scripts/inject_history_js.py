path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace handleSinglePrediction to post data to backend MySQL API
old_pred_fn = '''            document.getElementById('confidenceBar').style.width = confidence;
            document.getElementById('selectedModelLabel').innerText = modelLabel;
            document.getElementById('uiClosedLoans').innerText = document.getElementById('closedLoans').value;
            document.getElementById('uiActiveLoans').innerText = document.getElementById('activeLoans').value;
        }'''

new_pred_fn = '''            document.getElementById('confidenceBar').style.width = confidence;
            document.getElementById('selectedModelLabel').innerText = modelLabel;
            document.getElementById('uiClosedLoans').innerText = document.getElementById('closedLoans').value;
            document.getElementById('uiActiveLoans').innerText = document.getElementById('activeLoans').value;

            // Automatically persist assessment to MySQL database
            fetch('/api/assessment', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    prospectId: document.getElementById('prospectId').value || 'PROSPECT_UNKNOWN',
                    incomeLevel: document.getElementById('incomeLevel').selectedOptions[0].text,
                    loanAmount: document.getElementById('loanAmount').value || 0,
                    dtiRatio: document.getElementById('dtiRatio').value || 0,
                    closedLoans: document.getElementById('closedLoans').value || 0,
                    activeLoans: document.getElementById('activeLoans').value || 0,
                    cibilScore: cibil,
                    delinquencies: delinquencies,
                    creditAge: document.getElementById('creditAge').value || 0,
                    empType: document.getElementById('empType').selectedOptions[0].text,
                    modelLabel: modelLabel,
                    riskCategory: riskCategory,
                    confidence: confidence
                })
            }).then(res => res.json())
              .then(data => {
                  console.log("Logged to MySQL:", data);
              }).catch(err => console.error("Error logging to MySQL:", err));
        }'''

if old_pred_fn in text:
    text = text.replace(old_pred_fn, new_pred_fn)
    print("Replaced handleSinglePrediction!")
else:
    print("Warning: old_pred_fn not found")

# Replace processBatch to log scanned file to MySQL
old_batch_fn = '''            const tbody = document.getElementById('batchTableBody');
            tbody.innerHTML = currentBatchData.map((item, index) => `
                <tr>
                    <td class="p-3 font-mono font-semibold">${item.id}</td>
                    <td class="p-3">${item.cibil}</td>
                    <td class="p-3">${item.dti}</td>
                    <td class="p-3">${item.income}</td>
                    <td class="p-3"><span class="px-2 py-1 rounded ${item.badge} text-xs font-semibold">${item.risk}</span></td>
                    <td class="p-3 text-center">
                        <button onclick="exportBatchAssessment(${index})" class="px-3 py-1 bg-slate-700 hover:bg-indigo-600 hover:text-white rounded text-xs text-slate-300 font-medium transition-all flex items-center gap-1.5 mx-auto">
                            <i class="fa-solid fa-file-pdf"></i> Export
                        </button>
                    </td>
                </tr>
            `).join('');
        }'''

new_batch_fn = '''            const tbody = document.getElementById('batchTableBody');
            tbody.innerHTML = currentBatchData.map((item, index) => `
                <tr>
                    <td class="p-3 font-mono font-semibold">${item.id}</td>
                    <td class="p-3">${item.cibil}</td>
                    <td class="p-3">${item.dti}</td>
                    <td class="p-3">${item.income}</td>
                    <td class="p-3"><span class="px-2 py-1 rounded ${item.badge} text-xs font-semibold">${item.risk}</span></td>
                    <td class="p-3 text-center">
                        <button onclick="exportBatchAssessment(${index})" class="px-3 py-1 bg-slate-700 hover:bg-indigo-600 hover:text-white rounded text-xs text-slate-300 font-medium transition-all flex items-center gap-1.5 mx-auto">
                            <i class="fa-solid fa-file-pdf"></i> Export
                        </button>
                    </td>
                </tr>
            `).join('');

            // Log batch scan to MySQL
            const fileName = document.getElementById('fileName').innerText || 'batch_upload.csv';
            const p1 = currentBatchData.filter(d => d.risk.includes('P1')).length;
            const p2 = currentBatchData.filter(d => d.risk.includes('P2')).length;
            const p3 = currentBatchData.filter(d => d.risk.includes('P3')).length;
            const p4 = currentBatchData.filter(d => d.risk.includes('P4')).length;

            fetch('/api/scanned-file', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    fileName: fileName,
                    totalRecords: currentBatchData.length,
                    p1Count: p1,
                    p2Count: p2,
                    p3Count: p3,
                    p4Count: p4,
                    status: 'Completed'
                })
            }).then(res => res.json())
              .then(data => console.log("Logged scanned file to MySQL:", data))
              .catch(err => console.error("Error logging batch to MySQL:", err));
        }'''

if old_batch_fn in text:
    text = text.replace(old_batch_fn, new_batch_fn)
    print("Replaced processBatch!")
else:
    print("Warning: old_batch_fn not found")

# Add JavaScript functions to switch subview and fetch history
history_js_functions = '''
        // --- MySQL History Functions ---
        let currentAnalyticsSubView = 'charts';

        function switchAnalyticsSubView(view) {
            currentAnalyticsSubView = view;
            const chartsBtn = document.getElementById('btn-sub-charts');
            const historyBtn = document.getElementById('btn-sub-history');
            const chartsContainer = document.getElementById('subview-charts');
            const historyContainer = document.getElementById('subview-history');
            const modelTabs = document.getElementById('analyticsModelTabs');

            if (view === 'charts') {
                chartsContainer.classList.remove('hidden');
                historyContainer.classList.add('hidden');
                modelTabs.classList.remove('opacity-30', 'pointer-events-none');
                chartsBtn.className = "px-3 py-1.5 rounded-md text-xs font-semibold bg-indigo-600 text-white transition-all flex items-center gap-1.5";
                historyBtn.className = "px-3 py-1.5 rounded-md text-xs font-semibold text-slate-400 hover:text-white transition-all flex items-center gap-1.5";
                renderChart();
            } else {
                chartsContainer.classList.add('hidden');
                historyContainer.classList.remove('hidden');
                modelTabs.classList.add('opacity-30', 'pointer-events-none');
                historyBtn.className = "px-3 py-1.5 rounded-md text-xs font-semibold bg-indigo-600 text-white transition-all flex items-center gap-1.5";
                chartsBtn.className = "px-3 py-1.5 rounded-md text-xs font-semibold text-slate-400 hover:text-white transition-all flex items-center gap-1.5";
                fetchHistoryFromDB();
            }
        }

        function fetchHistoryFromDB() {
            const timeEl = document.getElementById('lastRefreshedTime');
            if (timeEl) timeEl.innerText = "Refreshing...";

            fetch('/api/history')
                .then(res => res.json())
                .then(data => {
                    if (data.status === 'success') {
                        renderAssessmentHistoryTable(data.assessments);
                        renderScannedFilesTable(data.scanned_files);
                        if (timeEl) timeEl.innerText = "Updated: " + new Date().toLocaleTimeString();
                    }
                })
                .catch(err => {
                    console.error("Failed to load history:", err);
                    if (timeEl) timeEl.innerText = "Connection error";
                });
        }

        function renderScannedFilesTable(files) {
            const tbody = document.getElementById('scannedFilesTableBody');
            const countEl = document.getElementById('scannedFilesCount');
            if (countEl) countEl.innerText = `${files.length} files`;

            if (!files || files.length === 0) {
                tbody.innerHTML = `<tr><td colspan="8" class="p-4 text-center text-slate-500">No scanned datasets logged yet.</td></tr>`;
                return;
            }

            tbody.innerHTML = files.map(f => `
                <tr class="hover:bg-slate-700/30 transition-all">
                    <td class="p-3 font-semibold text-slate-200 flex items-center gap-2">
                        <i class="fa-regular fa-file-excel text-emerald-400"></i> ${f.file_name}
                    </td>
                    <td class="p-3 font-mono font-bold">${f.total_records}</td>
                    <td class="p-3"><span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-400 text-xs">${f.approved_p1_count}</span></td>
                    <td class="p-3"><span class="px-2 py-0.5 rounded bg-blue-500/20 text-blue-400 text-xs">${f.approved_p2_count}</span></td>
                    <td class="p-3"><span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-400 text-xs">${f.review_p3_count}</span></td>
                    <td class="p-3"><span class="px-2 py-0.5 rounded bg-rose-500/20 text-rose-400 text-xs">${f.rejected_p4_count}</span></td>
                    <td class="p-3"><span class="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 border border-emerald-500/20 text-[11px]">${f.scan_status}</span></td>
                    <td class="p-3 text-slate-400 text-[11px] font-mono">${f.created_at}</td>
                </tr>
            `).join('');
        }

        function renderAssessmentHistoryTable(records) {
            const tbody = document.getElementById('assessmentHistoryTableBody');
            const countEl = document.getElementById('assessmentsCount');
            if (countEl) countEl.innerText = `${records.length} records`;

            if (!records || records.length === 0) {
                tbody.innerHTML = `<tr><td colspan="9" class="p-4 text-center text-slate-500">No individual assessments found.</td></tr>`;
                return;
            }

            tbody.innerHTML = records.map(r => {
                let badgeClass = "bg-emerald-500/20 text-emerald-400";
                if (r.risk_category.includes('P4')) badgeClass = "bg-rose-500/20 text-rose-400";
                else if (r.risk_category.includes('P3')) badgeClass = "bg-amber-500/20 text-amber-400";
                else if (r.risk_category.includes('P2')) badgeClass = "bg-blue-500/20 text-blue-400";

                return `
                    <tr class="hover:bg-slate-700/30 transition-all">
                        <td class="p-3 font-mono font-semibold text-indigo-300">${r.prospect_id}</td>
                        <td class="p-3 font-semibold">${r.cibil_score}</td>
                        <td class="p-3">₹${Number(r.loan_amount).toLocaleString('en-IN')}</td>
                        <td class="p-3">${r.dti_ratio}%</td>
                        <td class="p-3 text-slate-300">
                            <span class="text-emerald-400 font-semibold">${r.completed_loans}</span> closed / 
                            <span class="text-amber-400 font-semibold">${r.ongoing_loans}</span> active
                        </td>
                        <td class="p-3"><span class="px-2 py-0.5 rounded ${badgeClass} text-xs font-semibold">${r.risk_category}</span></td>
                        <td class="p-3 font-mono">${r.confidence}</td>
                        <td class="p-3 text-slate-400 font-mono text-[11px]">${r.selected_model}</td>
                        <td class="p-3 text-slate-400 text-[11px] font-mono">${r.created_at}</td>
                    </tr>
                `;
            }).join('');
        }
'''

# Insert the history functions right before </script>
text = text.replace('</script>', history_js_functions + '\n    </script>')
print("Appended history JS functions!")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("index.html fully updated!")
