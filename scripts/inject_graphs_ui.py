path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Add Single Assessment Chart container inside activeResult in Tab 1
old_active_result_end = """                                <div class="bg-slate-900/40 p-4 rounded-lg space-y-2 border border-slate-700/50 text-xs mt-4">
                                    <div class="flex justify-between items-center cursor-pointer" onclick="document.getElementById('loanDetails').classList.toggle('hidden')">
                                        <h4 class="font-semibold text-slate-300">View Loan History Details</h4>
                                        <i class="fa-solid fa-chevron-down text-slate-400"></i>
                                    </div>
                                    <div id="loanDetails" class="hidden mt-2 pt-2 border-t border-slate-700/50 space-y-2">
                                        <div class="flex justify-between">
                                            <span class="text-slate-400">Completed Loans:</span>
                                            <span id="uiClosedLoans" class="text-slate-200">2</span>
                                        </div>
                                        <div class="flex justify-between">
                                            <span class="text-slate-400">Ongoing Loans:</span>
                                            <span id="uiActiveLoans" class="text-slate-200">1</span>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>"""

new_active_result_end = """                                <div class="bg-slate-900/40 p-4 rounded-lg space-y-2 border border-slate-700/50 text-xs mt-4">
                                    <div class="flex justify-between items-center cursor-pointer" onclick="document.getElementById('loanDetails').classList.toggle('hidden')">
                                        <h4 class="font-semibold text-slate-300">View Loan History Details</h4>
                                        <i class="fa-solid fa-chevron-down text-slate-400"></i>
                                    </div>
                                    <div id="loanDetails" class="hidden mt-2 pt-2 border-t border-slate-700/50 space-y-2">
                                        <div class="flex justify-between">
                                            <span class="text-slate-400">Completed Loans:</span>
                                            <span id="uiClosedLoans" class="text-slate-200">2</span>
                                        </div>
                                        <div class="flex justify-between">
                                            <span class="text-slate-400">Ongoing Loans:</span>
                                            <span id="uiActiveLoans" class="text-slate-200">1</span>
                                        </div>
                                    </div>
                                </div>

                                <!-- Applicant Parameter Radar/Bar Chart -->
                                <div class="bg-slate-900/40 p-3.5 rounded-lg border border-slate-700/50 mt-4">
                                    <div class="flex justify-between items-center mb-2">
                                        <h4 class="text-xs font-semibold text-indigo-300 flex items-center gap-1.5">
                                            <i class="fa-solid fa-chart-simple"></i> Applicant Metric Profile
                                        </h4>
                                        <span class="text-[10px] text-slate-400 font-mono">Normalized (0-100)</span>
                                    </div>
                                    <div class="relative w-full h-[180px]">
                                        <canvas id="singleAssessmentChart"></canvas>
                                    </div>
                                </div>
                            </div>
                        </div>"""

if old_active_result_end in text:
    text = text.replace(old_active_result_end, new_active_result_end)
    print("Added single assessment chart container to index.html!")
else:
    print("Warning: old_active_result_end not found")

# 2. Add Batch Upload Visual Graphs (Distribution & Risk breakdown)
old_batch_progress_header = """                    <div id="batchProgress" class="hidden bg-slate-800 border border-slate-700 rounded-xl p-6">
                        <div class="flex items-center justify-between mb-4">
                            <div class="flex items-center gap-3">
                                <i class="fa-solid fa-file-excel text-emerald-400 text-2xl"></i>
                                <div>
                                    <h4 id="fileName" class="font-semibold text-slate-200">Unseen_Dataset.xlsx</h4>
                                    <p class="text-xs text-slate-400">Prospects detected</p>
                                </div>
                            </div>
                            <button onclick="processBatch()" id="btnProcessBatch" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 rounded-lg text-sm text-white font-medium">
                                Run Pipeline Inference
                            </button>
                        </div>"""

new_batch_progress_header = """                    <div id="batchProgress" class="hidden bg-slate-800 border border-slate-700 rounded-xl p-6">
                        <div class="flex items-center justify-between mb-4">
                            <div class="flex items-center gap-3">
                                <i class="fa-solid fa-file-excel text-emerald-400 text-2xl"></i>
                                <div>
                                    <h4 id="fileName" class="font-semibold text-slate-200">Unseen_Dataset.xlsx</h4>
                                    <p class="text-xs text-slate-400" id="fileStatsSubtitle">Prospects detected</p>
                                </div>
                            </div>
                            <button onclick="processBatch()" id="btnProcessBatch" class="px-4 py-2 bg-indigo-600 hover:bg-indigo-500 rounded-lg text-sm text-white font-medium shadow-md shadow-indigo-600/30">
                                Run Pipeline Inference
                            </button>
                        </div>

                        <!-- Batch Data Analytics Charts (Displayed after processing) -->
                        <div id="batchChartsContainer" class="hidden grid grid-cols-1 md:grid-cols-2 gap-4 my-6 p-4 bg-slate-900/50 rounded-xl border border-slate-700/60">
                            <!-- Chart 1: Risk Category Distribution -->
                            <div class="p-3 bg-slate-800/80 rounded-lg border border-slate-700">
                                <h5 class="text-xs font-semibold text-indigo-300 mb-2 flex items-center gap-1.5">
                                    <i class="fa-solid fa-chart-pie"></i> Risk Category Distribution (P1 - P4)
                                </h5>
                                <div class="relative w-full h-[200px]">
                                    <canvas id="batchRiskChart"></canvas>
                                </div>
                            </div>

                            <!-- Chart 2: CIBIL vs DTI Scatter/Line Curve -->
                            <div class="p-3 bg-slate-800/80 rounded-lg border border-slate-700">
                                <h5 class="text-xs font-semibold text-indigo-300 mb-2 flex items-center gap-1.5">
                                    <i class="fa-solid fa-chart-line"></i> Portfolio CIBIL Scores Across Applicants
                                </h5>
                                <div class="relative w-full h-[200px]">
                                    <canvas id="batchMetricsChart"></canvas>
                                </div>
                            </div>
                        </div>"""

if old_batch_progress_header in text:
    text = text.replace(old_batch_progress_header, new_batch_progress_header)
    print("Added batch charts container to index.html!")
else:
    print("Warning: old_batch_progress_header not found")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("index.html UI updated!")
