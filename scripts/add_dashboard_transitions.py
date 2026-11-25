path = r"C:\Users\rajde\Desktop\2nd Sem Projects\Credit_Wise_AI\templates\index.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Add transition styles in <head>
transition_css = """    <style>
        /* Smooth Page Transition */
        body {
            opacity: 0;
            transition: opacity 0.35s ease-in-out;
        }
        body.loaded {
            opacity: 1;
        }
        .fade-out {
            opacity: 0 !important;
            transition: opacity 0.3s ease-in-out;
        }
    </style>"""

text = text.replace('</head>', transition_css + '\n</head>')

# 2. Add transition script right before </body>
transition_js = """    <script>
        // Smooth Page In
        window.addEventListener('DOMContentLoaded', () => {
            document.body.classList.add('loaded');
        });

        // Smooth Page Out for all internal links (like clicking home)
        document.querySelectorAll('a[href]').forEach(link => {
            const href = link.getAttribute('href');
            if (href && !href.startsWith('#') && !href.startsWith('javascript:')) {
                link.addEventListener('click', function(e) {
                    if (e.metaKey || e.ctrlKey) return;
                    e.preventDefault();
                    document.body.classList.add('fade-out');
                    setTimeout(() => {
                        window.location.href = href;
                    }, 280);
                });
            }
        });
    </script>"""

text = text.replace('</body>', transition_js + '\n</body>')

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("index.html updated with smooth transitions!")
