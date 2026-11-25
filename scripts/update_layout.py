import re

path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace main padding
text = text.replace('class="flex-1 overflow-y-auto p-6 md:p-10"', 'class="flex-1 overflow-y-auto p-4 md:p-6"')

# Find and replace the featureChart canvas and its parent container
target_chart = '<canvas id="featureChart" height="280"></canvas>'
replacement_chart = '<div class="relative w-full h-[310px] max-h-[48vh]">\n                            <canvas id="featureChart"></canvas>\n                        </div>'
if target_chart in text:
    text = text.replace(target_chart, replacement_chart)
    print("Replaced chart canvas wrapper")

# Tighten header and tab margins in tab-analytics
old_tab_header = '''            <!-- Tab 3: Model Analytics -->
            <div id="tab-analytics" class="tab-content hidden">
                <header class="mb-8">
                    <h2 class="text-3xl font-bold text-white mb-2">Model Analytics & Comparison</h2>
                    <p class="text-slate-400">Compare accuracy, F1-scores, and feature importances across all evaluated algorithms.</p>
                </header>

                <!-- Model Selection Tabs -->
                <div class="flex gap-4 mb-6 border-b border-slate-700 pb-3 overflow-x-auto">'''

new_tab_header = '''            <!-- Tab 3: Model Analytics -->
            <div id="tab-analytics" class="tab-content hidden">
                <header class="mb-3">
                    <h2 class="text-2xl font-bold text-white mb-0.5">Model Analytics & Comparison</h2>
                    <p class="text-xs text-slate-400">Compare accuracy, F1-scores, and feature importances across all evaluated algorithms.</p>
                </header>

                <!-- Model Selection Tabs -->
                <div class="flex gap-2.5 mb-3 border-b border-slate-700 pb-2 overflow-x-auto">'''

if old_tab_header in text:
    text = text.replace(old_tab_header, new_tab_header)
    print("Replaced tab header")
else:
    print("Warning: old_tab_header not matched directly")

# Adjust chartInstance options to maintainAspectRatio: false
old_opts = '''                options: {
                    responsive: true,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { ticks: { color: '#94a3b8' }, grid: { display: false } },
                        y: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' } }
                    }
                }'''

new_opts = '''                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { ticks: { color: '#94a3b8', font: { size: 11 } }, grid: { display: false } },
                        y: { ticks: { color: '#94a3b8', font: { size: 11 } }, grid: { color: '#334155' } }
                    }
                }'''

if old_opts in text:
    text = text.replace(old_opts, new_opts)
    print("Replaced chart options")
else:
    print("Warning: old_opts not matched directly")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Done updating index.html!")
