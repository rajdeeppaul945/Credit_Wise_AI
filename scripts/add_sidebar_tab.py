path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update Desktop Sidebar Navigation
old_nav = '''                <nav class="p-4 space-y-2">
                    <button onclick="switchTab('single')" id="nav-single" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium bg-indigo-600 text-white transition-all">
                        <i class="fa-solid fa-user-check"></i> Single Assessment
                    </button>
                    <button onclick="switchTab('batch')" id="nav-batch" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all">
                        <i class="fa-solid fa-file-csv"></i> Batch Inference
                    </button>
                    <button onclick="switchTab('analytics')" id="nav-analytics" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all">
                        <i class="fa-solid fa-chart-pie"></i> Model Analytics
                    </button>
                </nav>'''

new_nav = '''                <nav class="p-4 space-y-2">
                    <button onclick="switchTab('single')" id="nav-single" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium bg-indigo-600 text-white transition-all">
                        <i class="fa-solid fa-user-check"></i> Single Assessment
                    </button>
                    <button onclick="switchTab('batch')" id="nav-batch" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all">
                        <i class="fa-solid fa-file-csv"></i> Batch Inference
                    </button>
                    <button onclick="switchTab('analytics')" id="nav-analytics" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all">
                        <i class="fa-solid fa-chart-pie"></i> Model Analytics
                    </button>
                    <button onclick="switchTab('history')" id="nav-history" class="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all">
                        <i class="fa-solid fa-clock-rotate-left"></i> Analysis & File History
                    </button>
                </nav>'''

if old_nav in text:
    text = text.replace(old_nav, new_nav)
    print("Replaced desktop sidebar nav!")
else:
    print("Warning: old_nav not matched directly")

# 2. Update Mobile Header Navigation
old_mobile = '''                <div class="flex gap-2">
                    <button onclick="switchTab('single')" class="p-2 bg-slate-800 rounded text-xs">Single</button>
                    <button onclick="switchTab('batch')" class="p-2 bg-slate-800 rounded text-xs">Batch</button>
                    <button onclick="switchTab('analytics')" class="p-2 bg-slate-800 rounded text-xs">Analytics</button>
                </div>'''

new_mobile = '''                <div class="flex gap-1.5 flex-wrap">
                    <button onclick="switchTab('single')" class="px-2 py-1 bg-slate-800 rounded text-xs">Single</button>
                    <button onclick="switchTab('batch')" class="px-2 py-1 bg-slate-800 rounded text-xs">Batch</button>
                    <button onclick="switchTab('analytics')" class="px-2 py-1 bg-slate-800 rounded text-xs">Analytics</button>
                    <button onclick="switchTab('history')" class="px-2 py-1 bg-slate-800 rounded text-xs text-indigo-400">History</button>
                </div>'''

if old_mobile in text:
    text = text.replace(old_mobile, new_mobile)
    print("Replaced mobile nav!")
else:
    print("Warning: old_mobile not matched directly")

# 3. Simplify Model Analytics top tabs back to pure model buttons
old_subview_tabs = '''                <!-- Model Analytics & History Navigation -->
                <div class="flex items-center justify-between border-b border-slate-700 pb-2 mb-3">
                    <div class="flex gap-2.5 overflow-x-auto" id="analyticsModelTabs">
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

                    <!-- Toggle between Model Visualizations and Past Analysis History -->
                    <div class="flex bg-slate-800 p-1 rounded-lg border border-slate-700 gap-1">
                        <button onclick="switchAnalyticsSubView('charts')" id="btn-sub-charts" class="px-3 py-1.5 rounded-md text-xs font-semibold bg-indigo-600 text-white transition-all flex items-center gap-1.5">
                            <i class="fa-solid fa-chart-line"></i> Models & Charts
                        </button>
                        <button onclick="switchAnalyticsSubView('history')" id="btn-sub-history" class="px-3 py-1.5 rounded-md text-xs font-semibold text-slate-400 hover:text-white transition-all flex items-center gap-1.5">
                            <i class="fa-solid fa-clock-rotate-left"></i> Analysis & File History
                        </button>
                    </div>
                </div>

                <!-- Sub-View 1: Charts & Metrics -->
                <div id="subview-charts" class="grid grid-cols-1 lg:grid-cols-3 gap-4">'''

new_analytics_section = '''                <!-- Model Selection Tabs -->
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

                <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">'''

if old_subview_tabs in text:
    text = text.replace(old_subview_tabs, new_analytics_section)
    print("Replaced old_subview_tabs!")
else:
    print("Warning: old_subview_tabs not matched directly")

# 4. Move Sub-View 2 (History) to be its own top-level tab: Tab 4
old_history_div = '''                <!-- Sub-View 2: History & Database Logs (MySQL) -->
                <div id="subview-history" class="hidden space-y-6">'''

new_tab_4 = '''            </div>

            <!-- Tab 4: Analysis & File History (MySQL Database) -->
            <div id="tab-history" class="tab-content hidden space-y-5">
                <header class="mb-3">
                    <h2 class="text-2xl font-bold text-white mb-0.5">Analysis & File History</h2>
                    <p class="text-xs text-slate-400">Audit logs of all scanned datasets and applicant credit risk assessments stored in MySQL.</p>
                </header>

                <div class="space-y-6">'''

if old_history_div in text:
    text = text.replace(old_history_div, new_tab_4)
    print("Converted history section to dedicated Tab 4!")
else:
    print("Warning: old_history_div not matched directly")

# 5. Update switchTab function in JS
old_switch_tab = """        function switchTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
            document.getElementById('tab-' + tabName).classList.remove('hidden');

            ['single', 'batch', 'analytics'].forEach(t => {
                const nav = document.getElementById('nav-' + t);
                if (nav) {
                    if (t === tabName) {
                        nav.className = "w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium bg-indigo-600 text-white transition-all";
                    } else {
                        nav.className = "w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all";
                    }
                }
            });

            if (tabName === 'analytics') {
                renderChart();
            }
        }"""

new_switch_tab = """        function switchTab(tabName) {
            document.querySelectorAll('.tab-content').forEach(el => el.classList.add('hidden'));
            const target = document.getElementById('tab-' + tabName);
            if (target) target.classList.remove('hidden');

            ['single', 'batch', 'analytics', 'history'].forEach(t => {
                const nav = document.getElementById('nav-' + t);
                if (nav) {
                    if (t === tabName) {
                        nav.className = "w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium bg-indigo-600 text-white transition-all";
                    } else {
                        nav.className = "w-full flex items-center gap-3 px-4 py-3 rounded-lg text-sm font-medium text-slate-400 hover:bg-slate-700 hover:text-white transition-all";
                    }
                }
            });

            if (tabName === 'analytics') {
                renderChart();
            } else if (tabName === 'history') {
                fetchHistoryFromDB();
            }
        }"""

if old_switch_tab in text:
    text = text.replace(old_switch_tab, new_switch_tab)
    print("Updated switchTab function to include 'history'!")
else:
    print("Warning: old_switch_tab not matched directly")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("sidebar navigation updated successfully!")
