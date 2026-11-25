path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace lines around renderChart()
old_render_block = """        function renderChart() {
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

new_render_block = """        let chartRFInstance = null;
        let chartDTInstance = null;
        let chartLRInstance = null;

        function renderChart() {
            // 1. Render Random Forest Feature Importances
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

            // 2. Render Decision Tree Feature Importances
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

            // 3. Render Logistic Regression Absolute Coefficients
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

if old_render_block in text:
    text = text.replace(old_render_block, new_render_block)
    print("Replaced renderChart successfully!")
else:
    print("Warning: old_render_block not matched directly")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("index.html fully updated!")
