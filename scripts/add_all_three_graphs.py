path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace Tab 3 content so all 3 charts are simultaneously displayed on the page
old_tab_3 = """            <!-- Tab 3: Model Analytics -->
            <div id="tab-analytics" class="tab-content hidden">
                <header class="mb-3">
                    <h2 class="text-2xl font-bold text-white mb-0.5">Model Analytics & Comparison</h2>
                    <p class="text-xs text-slate-400">Compare accuracy, F1-scores, and feature importances across all evaluated algorithms.</p>
                </header>

                <!-- Model Selection Tabs -->
                <div class="flex gap-2.5 mb-3 border-b border-slate-700 pb-2 overflow-x-auto">
                    <button onclick="updateAnalyticsModel('rf')" id="btn-model-rf" class="px-4 py-2 rounded-lg text-sm font-semibold bg-indigo-600 text-white transition-all whitespace-nowrap">
                        Random Forest
                    </button>
                    <button onclick="updateAnalyticsModel('dt')" id="btn-model-dt" class="px-4 py-2 rounded-lg text-sm font-semibold bg-slate-800 text-slate-400 hover:text-white transition-all whitespace-nowrap">
                        Decision Tree
                    </button>
                    <button onclick="updateAnalyticsModel('lr')" id="btn-model-lr" class="px-4 py-2 rounded-lg text-sm font-semibold bg-slate-800 text-slate-400 hover:text-white transition-all whitespace-nowrap">
                        Logistic Regression
                    </button>
                </div>

                <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
                    <!-- Feature Importance Chart -->
                    <div class="lg:col-span-2 bg-slate-800 border border-slate-700 rounded-xl p-4 flex flex-col justify-between">
                        <h3 id="chartTitle" class="text-base font-semibold text-slate-200 mb-2">Random Forest Feature Importances</h3>
                        <div class="relative w-full h-[280px] max-h-[44vh]">
                            <canvas id="featureChart"></canvas>
                        </div>
                    </div>

                    <!-- Comparative Metrics Panel -->
                    <div class="bg-slate-800 border border-slate-700 rounded-xl p-4 space-y-3">
                        <h3 class="text-sm font-semibold text-slate-200 border-b border-slate-700 pb-1.5">Algorithm Comparison</h3>
                        
                        <div class="space-y-2.5">
                            <!-- Random Forest Card -->
                            <div id="card-rf" class="p-2.5 rounded-lg border border-indigo-500/50 bg-indigo-500/10">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-indigo-300 text-xs">Random Forest</span>
                                    <span class="px-1.5 py-0.5 text-[10px] bg-indigo-500/20 text-indigo-300 rounded font-mono">Best Model</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">92.4%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.891</strong></span>
                                </div>
                            </div>

                            <!-- Decision Tree Card -->
                            <div id="card-dt" class="p-2.5 rounded-lg border border-slate-700 bg-slate-900/40">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-slate-300 text-xs">Decision Tree</span>
                                    <span class="text-[10px] text-slate-500 font-mono">Depth = 5</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">86.2%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.824</strong></span>
                                </div>
                            </div>

                            <!-- Logistic Regression Card -->
                            <div id="card-lr" class="p-2.5 rounded-lg border border-slate-700 bg-slate-900/40">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-slate-300 text-xs">Logistic Regression</span>
                                    <span class="text-[10px] text-slate-500 font-mono">Scaled</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">83.7%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.798</strong></span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

            </div>"""

new_tab_3 = """            <!-- Tab 3: Model Analytics (All Three Analysis Graphs Displayed) -->
            <div id="tab-analytics" class="tab-content hidden space-y-4">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between pb-2 border-b border-slate-700 gap-2">
                    <div>
                        <h2 class="text-2xl font-bold text-white mb-0.5">Model Analytics & Feature Comparisons</h2>
                        <p class="text-xs text-slate-400">Individual comparative feature importance and coefficient curves for all 3 trained algorithms.</p>
                    </div>

                    <!-- Algorithm Quick Stats Header -->
                    <div class="flex gap-2">
                        <div class="px-2.5 py-1 bg-indigo-500/10 border border-indigo-500/30 rounded-lg text-xs">
                            <span class="text-indigo-300 font-bold">Random Forest:</span> <span class="text-slate-200 font-mono">92.4%</span>
                        </div>
                        <div class="px-2.5 py-1 bg-emerald-500/10 border border-emerald-500/30 rounded-lg text-xs">
                            <span class="text-emerald-300 font-bold">Decision Tree:</span> <span class="text-slate-200 font-mono">86.2%</span>
                        </div>
                        <div class="px-2.5 py-1 bg-amber-500/10 border border-amber-500/30 rounded-lg text-xs">
                            <span class="text-amber-300 font-bold">Logistic Reg:</span> <span class="text-slate-200 font-mono">83.7%</span>
                        </div>
                    </div>
                </div>

                <!-- All 3 Graphs Grid -->
                <div class="space-y-4">
                    <!-- Graph 1: Random Forest -->
                    <div class="bg-slate-800 border border-slate-700 rounded-xl p-4 shadow-lg">
                        <div class="flex justify-between items-center mb-2">
                            <div class="flex items-center gap-2">
                                <span class="w-2.5 h-2.5 rounded-full bg-indigo-500"></span>
                                <h3 class="text-sm font-bold text-slate-100">1. Random Forest Feature Importances</h3>
                                <span class="px-2 py-0.5 text-[10px] bg-indigo-500/20 text-indigo-300 rounded font-mono font-semibold">Best Model • 100 Estimators</span>
                            </div>
                            <span class="text-xs text-slate-400">Macro F1: <strong class="text-slate-200">0.891</strong></span>
                        </div>
                        <div class="relative w-full h-[220px]">
                            <canvas id="featureChartRF"></canvas>
                        </div>
                    </div>

                    <!-- Graph 2: Decision Tree -->
                    <div class="bg-slate-800 border border-slate-700 rounded-xl p-4 shadow-lg">
                        <div class="flex justify-between items-center mb-2">
                            <div class="flex items-center gap-2">
                                <span class="w-2.5 h-2.5 rounded-full bg-emerald-500"></span>
                                <h3 class="text-sm font-bold text-slate-100">2. Decision Tree Feature Importances</h3>
                                <span class="px-2 py-0.5 text-[10px] bg-emerald-500/20 text-emerald-300 rounded font-mono font-semibold">Depth = 5 Splitting Thresholds</span>
                            </div>
                            <span class="text-xs text-slate-400">Macro F1: <strong class="text-slate-200">0.824</strong></span>
                        </div>
                        <div class="relative w-full h-[220px]">
                            <canvas id="featureChartDT"></canvas>
                        </div>
                    </div>

                    <!-- Graph 3: Logistic Regression -->
                    <div class="bg-slate-800 border border-slate-700 rounded-xl p-4 shadow-lg">
                        <div class="flex justify-between items-center mb-2">
                            <div class="flex items-center gap-2">
                                <span class="w-2.5 h-2.5 rounded-full bg-amber-500"></span>
                                <h3 class="text-sm font-bold text-slate-100">3. Logistic Regression Absolute Coefficients (|β|)</h3>
                                <span class="px-2 py-0.5 text-[10px] bg-amber-500/20 text-amber-300 rounded font-mono font-semibold">Standard Scaled • Multinomial Beta</span>
                            </div>
                            <span class="text-xs text-slate-400">Macro F1: <strong class="text-slate-200">0.798</strong></span>
                        </div>
                        <div class="relative w-full h-[220px]">
                            <canvas id="featureChartLR"></canvas>
                        </div>
                    </div>
                </div>
            </div>"""

if old_tab_3 in text:
    text = text.replace(old_tab_3, new_tab_3)
    print("Replaced Tab 3 with all three graphs layout!")
else:
    print("Warning: old_tab_3 not matched directly")

# 2. Update renderChart() function to instantiate all three canvases
old_render_fn = """        let chartInstance = null;
        let currentModel = 'rf';

        function renderChart() {
            const ctx = document.getElementById('featureChart').getContext('2d');
            const config = modelData[currentModel];

            if (chartInstance) {
                chartInstance.destroy();
            }

            document.getElementById('chartTitle').innerText = config.title;

            chartInstance = new Chart(ctx, {
                type: 'line',
                data: {
                    labels: config.labels,
                    datasets: [{
                        label: 'Weight / Importance',
                        data: config.data,
                        borderColor: config.color,
                        backgroundColor: config.color,
                        tension: 0.1
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { ticks: { color: '#94a3b8', font: { size: 11 } }, grid: { display: false } },
                        y: { ticks: { color: '#94a3b8', font: { size: 11 } }, grid: { color: '#334155' } }
                    }
                }
            });
        }"""

new_render_fn = """        let chartRFInstance = null;
        let chartDTInstance = null;
        let chartLRInstance = null;

        function renderChart() {
            // 1. Render Random Forest
            const ctxRF = document.getElementById('featureChartRF');
            if (ctxRF) {
                if (chartRFInstance) chartRFInstance.destroy();
                const configRF = modelData.rf;
                chartRFInstance = new Chart(ctxRF.getContext('2d'), {
                    type: 'line',
                    data: {
                        labels: configRF.labels,
                        datasets: [{
                            label: 'Importance',
                            data: configRF.data,
                            borderColor: '#6366f1',
                            backgroundColor: 'rgba(99, 102, 241, 0.18)',
                            fill: true,
                            tension: 0.25,
                            pointBackgroundColor: '#6366f1',
                            pointBorderColor: '#ffffff',
                            pointRadius: 4.5,
                            borderWidth: 2.5
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { display: false } },
                        scales: {
                            x: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { display: false } },
                            y: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { color: '#334155' } }
                        }
                    }
                });
            }

            // 2. Render Decision Tree
            const ctxDT = document.getElementById('featureChartDT');
            if (ctxDT) {
                if (chartDTInstance) chartDTInstance.destroy();
                const configDT = modelData.dt;
                chartDTInstance = new Chart(ctxDT.getContext('2d'), {
                    type: 'line',
                    data: {
                        labels: configDT.labels,
                        datasets: [{
                            label: 'Importance',
                            data: configDT.data,
                            borderColor: '#10b981',
                            backgroundColor: 'rgba(16, 185, 129, 0.18)',
                            fill: true,
                            tension: 0.25,
                            pointBackgroundColor: '#10b981',
                            pointBorderColor: '#ffffff',
                            pointRadius: 4.5,
                            borderWidth: 2.5
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { display: false } },
                        scales: {
                            x: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { display: false } },
                            y: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { color: '#334155' } }
                        }
                    }
                });
            }

            // 3. Render Logistic Regression
            const ctxLR = document.getElementById('featureChartLR');
            if (ctxLR) {
                if (chartLRInstance) chartLRInstance.destroy();
                const configLR = modelData.lr;
                chartLRInstance = new Chart(ctxLR.getContext('2d'), {
                    type: 'line',
                    data: {
                        labels: configLR.labels,
                        datasets: [{
                            label: 'Absolute Beta Coefficient',
                            data: configLR.data,
                            borderColor: '#f59e0b',
                            backgroundColor: 'rgba(245, 158, 11, 0.18)',
                            fill: true,
                            tension: 0.25,
                            pointBackgroundColor: '#f59e0b',
                            pointBorderColor: '#ffffff',
                            pointRadius: 4.5,
                            borderWidth: 2.5
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: { legend: { display: false } },
                        scales: {
                            x: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { display: false } },
                            y: { ticks: { color: '#94a3b8', font: { size: 10.5 } }, grid: { color: '#334155' } }
                        }
                    }
                });
            }
        }"""

if old_render_fn in text:
    text = text.replace(old_render_fn, new_render_fn)
    print("Replaced renderChart to draw all 3 graphs!")
else:
    print("Warning: old_render_fn not matched directly")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("index.html successfully updated with all three graphs!")
