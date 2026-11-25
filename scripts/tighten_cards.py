path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace padding and spacing in the analytics tab cards
old_cards = '''                <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
                    <!-- Feature Importance Chart -->
                    <div class="lg:col-span-2 bg-slate-800 border border-slate-700 rounded-xl p-6">
                        <h3 id="chartTitle" class="text-lg font-semibold text-slate-200 mb-4">Random Forest Feature Importances</h3>
                        <div class="relative w-full h-[310px] max-h-[48vh]">
                            <canvas id="featureChart"></canvas>
                        </div>
                    </div>

                    <!-- Comparative Metrics Panel -->
                    <div class="bg-slate-800 border border-slate-700 rounded-xl p-6 space-y-6">
                        <h3 class="font-semibold text-slate-200 border-b border-slate-700 pb-2">Algorithm Comparison</h3>
                        
                        <div class="space-y-4">
                            <!-- Random Forest Card -->
                            <div id="card-rf" class="p-3 rounded-lg border border-indigo-500/50 bg-indigo-500/10">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-indigo-300 text-sm">Random Forest</span>
                                    <span class="px-2 py-0.5 text-xs bg-indigo-500/20 text-indigo-300 rounded font-mono">Best Model</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">92.4%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.891</strong></span>
                                </div>
                            </div>

                            <!-- Decision Tree Card -->
                            <div id="card-dt" class="p-3 rounded-lg border border-slate-700 bg-slate-900/40">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-slate-300 text-sm">Decision Tree</span>
                                    <span class="text-xs text-slate-500 font-mono">Depth = 5</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">86.2%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.824</strong></span>
                                </div>
                            </div>

                            <!-- Logistic Regression Card -->
                            <div id="card-lr" class="p-3 rounded-lg border border-slate-700 bg-slate-900/40">
                                <div class="flex justify-between items-center mb-1">
                                    <span class="font-semibold text-slate-300 text-sm">Logistic Regression</span>
                                    <span class="text-xs text-slate-500 font-mono">Scaled</span>
                                </div>
                                <div class="flex justify-between text-xs text-slate-400">
                                    <span>Accuracy: <strong class="text-slate-200">83.7%</strong></span>
                                    <span>Macro F1: <strong class="text-slate-200">0.798</strong></span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>'''

new_cards = '''                <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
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
                </div>'''

if old_cards in text:
    text = text.replace(old_cards, new_cards)
    print("Replaced cards with compact version")
else:
    print("Warning: old_cards not matched directly")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Finished tightening!")
