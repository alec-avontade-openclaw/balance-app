#!/usr/bin/env python3
"""Write generate_html and all remaining methods."""
import json, os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(SCRIPT_DIR, "chinese_app.py")

def append_code(code):
    with open(TARGET, 'a') as f:
        f.write(code)
    import py_compile
    try:
        py_compile.compile(TARGET, doraise=True)
        print(f"SYNTAX OK - appended {len(code)} chars")
        return True
    except py_compile.PyCompileError as e:
        print(f"SYNTAX ERROR: {e}")
        return False

# The generate_html method - split into parts because it's huge
# Part A: function signature + open + CSS + study log computation + HTML shell
partA = '''

    def generate_html(self):
        """Generate HTML app - brilliant single file design with study integration"""
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        active_phrases = self.get_active_phrases()
        total_phrases = sum(len(cat["phrases"]) for cat in active_phrases.values())
        
        lang_key = self.current_language
        learned_list = self.progress.get("language", {}).get(lang_key, [])
        if not learned_list:
            learned_list = self.progress.get("learned", [])
        learned_count = len(learned_list)
        progress_percent = int((learned_count / total_phrases) * 100) if total_phrases > 0 else 0
        to_learn = max(0, total_phrases - learned_count)
        streak = self.progress.get("streak", 0)
        
        if self.current_language == "spanish":
            lang_flag = "\\U0001f1ea\\U0001f1f8"
            lang_display = "Spanish"
        else:
            lang_flag = "\\U0001f1e8\\U0001f1f3"
            lang_display = "Chinese"
        
        # Build study log table rows
        study = self.study_log
        week_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        study_rows = ""
        for day in week_days:
            entry = study.get("daily", {}).get(day, {})
            passage = entry.get("passage", "")
            insight = entry.get("insight", "")
            application = entry.get("application", "")
            completed = entry.get("completed", False)
            icon = "\\u2705" if completed else "\\u2B1C"
            row_class = 'class="study-done"' if completed else ""
            study_rows += """
                <tr {} onclick="openStudyEntry('{}')">
                    <td class="day-col">{} {}</td>
                    <td class="passage-col">{}</td>
                    <td class="insight-col">{}</td>
                    <td class="apply-col">{}</td>
                </tr>""".format(row_class, day, icon, day, 
                               passage if passage else "\\u2014",
                               insight if insight else "\\u2014",
                               application if application else "\\u2014")
        
        completed_days = sum(1 for d in week_days if study.get("daily", {}).get(d, {}).get("completed", False))
'''

if not append_code(partA):
    sys.exit(1)

# Part B: The HTML template
partB = '''
        html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Balance App - 100 Essential Expressions</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
            background: #0a0a0a;
            color: #fff;
            margin: 0;
            padding: 20px;
        }
        .app-container { max-width: 960px; margin: 0 auto; }
        
        /* ===== TAB BAR ===== */
        .tab-bar {
            display: flex; background: #111; border-radius: 10px;
            overflow: hidden; margin-bottom: 20px; border: 1px solid #222;
        }
        .tab-btn {
            flex: 1; padding: 12px 8px; text-align: center; cursor: pointer;
            color: #666; font-size: 0.9rem; border: none; background: transparent;
            transition: all 0.2s; font-weight: 500;
        }
        .tab-btn.active { background: #1a1a1a; color: #fff; border-bottom: 2px solid #e10600; }
        .tab-btn:hover { color: #ccc; }
        .tab-content { display: none; }
        .tab-content.active { display: block; }
        
        /* ===== LANGUAGE TAB ===== */
        .header { text-align: center; padding: 25px 0; border-bottom: 1px solid #333; margin-bottom: 25px; }
        h1 { font-size: 2.5rem; font-weight: 300; color: #fff; margin: 0; }
        h1 span { color: #e10600; }
        .subtitle { color: #888; font-size: 0.9rem; margin: 5px 0 0 0; }
        .progress-bar {
            background: #333; height: 10px; border-radius: 5px;
            margin: 15px auto; width: 80%; max-width: 400px; overflow: hidden;
        }
        .progress-fill { background: #e10600; height: 100%; transition: width 0.3s ease; }
        .progress-text { color: #aaa; font-size: 0.9rem; margin-top: 10px; }
        .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 25px; }
        .stat-card { background: #1a1a1a; border-radius: 8px; padding: 15px; text-align: center; border: 1px solid #333; }
        .stat-number { font-size: 1.8rem; font-weight: bold; color: #e10600; }
        .stat-label { color: #888; font-size: 0.8rem; margin-top: 5px; }
        .search-box { background: #1a1a1a; border: 1px solid #333; border-radius: 8px; padding: 12px; margin-bottom: 15px; display: flex; gap: 8px; }
        .search-input { flex: 1; background: transparent; border: 1px solid #444; border-radius: 4px; padding: 10px; color: white; font-size: 0.95rem; }
        .search-input:focus { outline: none; border-color: #e10600; }
        .language-switch { display: flex; gap: 10px; justify-content: center; margin: 20px 0; }
        .btn { background: #333; color: white; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; font-size: 0.9rem; }
        .btn:hover { background: #444; }
        .btn-active { background: #e10600 !important; }
        .btn-green { background: #4CAF50 !important; }
        .btn-small { padding: 4px 10px; font-size: 0.8rem; }
        
        .categories { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 15px; margin-bottom: 40px; }
        .category-card { background: #1a1a1a; border-radius: 8px; padding: 15px; cursor: pointer; border: 1px solid #333; transition: border-color 0.2s; }
        .category-card:hover { border-color: #e10600; }
        .category-header { display: flex; align-items: center; margin-bottom: 12px; }
        .category-icon { font-size: 1.5rem; margin-right: 12px; }
        .category-title { font-size: 1.05rem; font-weight: 600; }
        .category-count { color: #888; font-size: 0.8rem; margin-top: 3px; }
        .phrase-list { display: none; margin-top: 12px; }
        .phrase-card { background: #222; border-radius: 6px; padding: 12px; margin-bottom: 8px; border-left: 3px solid #333; transition: all 0.3s; }
        .phrase-card.learned { border-left-color: #4CAF50; opacity: 0.85; }
        .phrase-english { font-weight: 600; font-size: 0.95rem; color: #fff; }
        .phrase-chinese { font-size: 1.2rem; color: #fff; margin-top: 4px; }
        .phrase-pinyin { color: #e10600; font-style: italic; font-size: 0.9rem; }
        .phrase-meaning { color: #aaa; font-size: 0.85rem; margin-top: 2px; }
        .phrase-sounds { color: #666; font-size: 0.8rem; font-style: italic; margin-top: 2px; }
        .phrase-actions { margin-top: 8px; display: flex; gap: 6px; }
        
        .spiritual-block { background: #1a1a1a; border: 1px solid #444; border-radius: 8px; padding: 20px; margin: 20px 0; text-align: center; }
        .spiritual-block h2 { color: #4CAF50; font-size: 1.1rem; margin: 0 0 8px 0; }
        .spiritual-block p { color: #ccc; font-size: 0.9rem; margin: 0; }
        .age-focus { background: #1a1a1a; border: 1px solid #444; border-radius: 8px; padding: 20px; margin: 20px 0; }
        .age-focus h3 { color: #e10600; font-size: 1rem; margin: 0 0 8px 0; }
        .age-focus p { color: #ccc; font-size: 0.85rem; margin: 4px 0; }
        
        .footer { text-align: center; margin-top: 40px; padding-top: 20px; border-top: 1px solid #333; color: #666; font-size: 0.85rem; }
        
        /* ===== STUDY TAB ===== */
        .study-header { text-align: center; padding: 20px 0; border-bottom: 1px solid #333; margin-bottom: 20px; }
        .study-header h1 { font-size: 1.8rem; }
        .study-grid { display: grid; gap: 15px; }
        .study-card { background: #1a1a1a; border-radius: 8px; padding: 16px; border: 1px solid #333; }
        .study-card h3 { color: #4CAF50; font-size: 1rem; margin: 0 0 8px 0; }
        .study-card p { color: #ccc; font-size: 0.9rem; margin: 4px 0; line-height: 1.5; }
        .study-card .q { color: #e10600; font-weight: 600; }
        .study-table { width: 100%; border-collapse: collapse; margin: 15px 0; }
        .study-table th, .study-table td { padding: 10px 8px; text-align: left; border-bottom: 1px solid #333; font-size: 0.85rem; }
        .study-table th { color: #888; font-weight: 500; }
        .study-table tr.study-done { opacity: 0.7; }
        .study-table tr { cursor: pointer; }
        .study-table tr:hover { background: #1a1a1a; }
        .day-col { white-space: nowrap; width: 70px; }
        .passage-col { width: 25%; }
        .insight-col { width: 30%; }
        .apply-col { width: 25%; }
        
        /* Modal */
        .modal-overlay { display: none; position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.7); z-index: 100; align-items: center; justify-content: center; }
        .modal-overlay.active { display: flex; }
        .modal-content { background: #1a1a1a; border: 1px solid #333; border-radius: 10px; padding: 20px; max-width: 500px; width: 90%; max-height: 80vh; overflow-y: auto; }
        .modal-content h2 { margin: 0 0 15px 0; font-size: 1.2rem; }
        .modal-content label { color: #888; font-size: 0.85rem; display: block; margin-top: 10px; }
        .modal-content input, .modal-content textarea { width: 100%; padding: 8px; background: #222; border: 1px solid #444; border-radius: 4px; color: white; font-size: 0.9rem; margin-top: 4px; }
        .modal-content textarea { min-height: 60px; }
        .modal-actions { display: flex; gap: 8px; margin-top: 15px; justify-content: flex-end; }
        
        @media (max-width: 600px) {
            body { padding: 10px; }
            h1 { font-size: 1.5rem; }
            .stats { grid-template-columns: repeat(2, 1fr); gap: 8px; }
            .categories { grid-template-columns: 1fr; gap: 10px; }
            .footer { font-size: 0.75rem; }
            .tab-btn { font-size: 0.8rem; padding: 10px 4px; }
            .study-table th, .study-table td { font-size: 0.75rem; padding: 6px 4px; }
        }
    </style>
</head>
<body>
<div class="app-container">
    <!-- Tab Bar -->
    <div class="tab-bar">
        <button class="tab-btn active" id="tab-lang-btn" onclick="switchTab('language')">\\U0001f310 Language</button>
        <button class="tab-btn" id="tab-study-btn" onclick="switchTab('study')">\\U0001f54a\\ufe0f Study</button>
    </div>

    <!-- ===== TAB 1: LANGUAGE ===== -->
    <div class="tab-content active" id="tab-language">
        <div class="header">
            <h1>''' + lang_flag + " " + lang_display + ''' <span>Language</span> App</h1>
            <p class="subtitle">Growth &amp; Balance \\u2022 Interactive Learning \\u2022 ''' + now + '''</p>
        </div>
        
        <div class="progress-bar">
            <div class="progress-fill" style="width:''' + str(progress_percent) + '''%;"></div>
        </div>
        <div class="progress-text">''' + str(learned_count) + '/' + str(total_phrases) + ''' phrases learned (''' + str(progress_percent) + '''%)</div>
        
        <div class="stats">
''' + "\n".join(f'''            <div class="stat-card"><div class="stat-number">{v}</div><div class="stat-label">{l}</div></div>''' for v, l in [
    (str(total_phrases), "Total Phrases"),
    (str(learned_count), "Learned"),
    (str(to_learn), "To Learn"),
    (str(streak), "Day Streak")
]) + '''
        </div>
        
        <div class="search-box">
            <input type="text" class="search-input" id="searchInput" placeholder="Search phrases..." oninput="filterPhrases()">
        </div>
        
        <div class="spiritual-block">
            <h2>\\U0001f54a\\ufe0f Daily Text</h2>
            <p>''' + (self.daily_text or "Isaiah 58-59 \\u2014 This week's Bible reading") + '''</p>
        </div>
        
        <div class="age-focus">
            <h3>\\U0001f4ac How to Ask Age in Chinese</h3>
            <p>"\\u4f60\\u591a\\u5927\\u4e86\\uff1f" (N\\u01d0 du\\u014d d\\u00e0 le?) \\u2014 Ask anyone (adult/child).</p>
            <p>"\\u4f60\\u51e0\\u5c81\\uff1f" (N\\u01d0 j\\u01d0 su\\u00ec?) \\u2014 Only for children under 10.</p>
            <p><em>"All work and no play + pray is a dead end." \\u2014 Hamede</em></p>
        </div>
        
        <div class="language-switch">
            <button class="btn btn-active" onclick="switchLanguage('chinese')">\\U0001f1e8\\U0001f1f3 Chinese</button>
            <button class="btn" onclick="switchLanguage('spanish')">\\U0001f1ea\\U0001f1f8 Spanish</button>
        </div>
        
        {CATEGORIES}
        
        <div class="footer">
            <p>Balance App \\u2022 98 essential expressions \\u2022 Interactive learning \\u2022 Progress tracking</p>
            <p>Growth and Balance Skill \\u2022 Hand-crafted with skill</p>
        </div>
    </div>

    <!-- ===== TAB 2: STUDY ===== -->
    <div class="tab-content" id="tab-study">
        <div class="study-header">
            <h1>\\U0001f54a\\ufe0f Weekly Bible Study</h1>
            <p class="subtitle">''' + study.get("week_start", "2026-05-04") + " to " + study.get("week_end", "2026-05-10") + ''' \\u2022 Isaiah 58-59</p>
        </div>
        
        <div class="progress-text" style="margin-bottom:15px;">
            \\U0001f4cb ''' + str(completed_days) + '''/7 days completed
        </div>
        
        <div class="progress-bar" style="height:6px; max-width:100%;">
            <div class="progress-fill" style="width:''' + str(int(completed_days/7*100)) + '''%;"></div>
        </div>
        
        <div class="study-card">
            <h3>\\U0001f4d6 This Week's Passage: Isaiah 58-59</h3>
            <p><strong>Theme:</strong> True Worship, Fasting, and Jehovah's Salvation</p>
            <p><strong>Key Verse:</strong> Isaiah 58:6-7</p>
            
            <h3 style="margin-top:15px;">\\u2753 Study Questions</h3>
            <p><span class="q">1.</span> <strong>What Does This Text Tell Me About Jehovah?</strong><br>What do we learn about Jehovah's view of true religion from Isaiah 58?</p>
            <p><span class="q">2.</span> <strong>How Can I Apply These Principles?</strong><br>What kind of "fast" does Jehovah accept?</p>
            <p><span class="q">3.</span> <strong>What Example Does This Set for Christians?</strong><br>How did Jesus embody the principles of Isaiah 58?</p>
            <p><span class="q">4.</span> <strong>How Does This Strengthen My Hope?</strong><br>How does Isaiah 59 point forward to the Messiah?</p>
        </div>
        
        <div class="study-card">
            <h3>\\U0001f4ca Daily Study Log</h3>
            <p>Tap any day to record your study notes and mark it complete:</p>
            <table class="study-table">
                <thead>
                    <tr><th class="day-col">Day</th><th class="passage-col">Passage</th><th class="insight-col">Insight</th><th class="apply-col">Application</th></tr>
                </thead>
                <tbody>
''' + study_rows + '''
                </tbody>
            </table>
        </div>
        
        <div class="study-card">
            <h3>\\U0001f9fe Growth &amp; Balance Protocol</h3>
            <p><strong>Daily Process:</strong> Before starting work, spend time on the spiritual block. Read the passage, work through the 4 questions, and log your thoughts.</p>
            <p><strong>Weekly Review:</strong> At the end of the week, review what you've learned and how it shaped your week.</p>
            <p><em>"All work and no play + pray is a dead end." \\u2014 Hamede</em></p>
        </div>
    </div>
</div>

<!-- Study Entry Modal -->
<div class="modal-overlay" id="study-modal">
    <div class="modal-content">
        <h2 id="modal-day-title">Study Entry</h2>
        <label for="modal-passage">Passage Studied</label>
        <input type="text" id="modal-passage" placeholder="e.g. Isaiah 58:1-5">
        <label for="modal-insight">Key Insight</label>
        <textarea id="modal-insight" placeholder="What did you learn about Jehovah from this passage?"></textarea>
        <label for="modal-application">Personal Application</label>
        <textarea id="modal-application" placeholder="How can you apply this today?"></textarea>
        <div style="margin-top:12px;">
            <label><input type="checkbox" id="modal-completed"> Mark as completed for the day</label>
        </div>
        <div class="modal-actions">
            <button class="btn" onclick="closeStudyModal()">Cancel</button>
            <button class="btn btn-green" onclick="saveStudyEntry()">\\U0001f4be Save</button>
        </div>
    </div>
</div>

<script>
let currentStudyDay = null;

function switchTab(name) {
    document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
    document.getElementById('tab-' + name).classList.add('active');
    document.getElementById('tab-' + name + '-btn').classList.add('active');
}

function toggleCategory(catId) {
    const list = document.getElementById('phrases-' + catId);
    if (!list) return;
    const isVisible = list.style.display === 'block';
    document.querySelectorAll('.phrase-list').forEach(el => el.style.display = 'none');
    list.style.display = isVisible ? 'none' : 'block';
}

function filterPhrases() {
    const q = document.getElementById('searchInput').value.toLowerCase();
    document.querySelectorAll('.phrase-card').forEach(card => {
        const text = card.textContent.toLowerCase();
        card.style.display = text.includes(q) ? 'block' : 'none';
    });
}

function switchLanguage(lang) {
    fetch('/switch-language?lang=' + lang)
        .then(r => r.json())
        .then(d => { if (d.success) location.reload(); });
}

function toggleLearned(phraseId, btn) {
    fetch('/toggle-learned?phrase=' + encodeURIComponent(phraseId))
        .then(r => r.json())
        .then(d => {
            if (d.success) {
                btn.textContent = d.learned ? '\\u2705 Learned' : '\\u2B1C Mark Learned';
                if (d.learned) {
                    btn.closest('.phrase-card').classList.add('learned');
                    btn.classList.add('btn-green');
                } else {
                    btn.closest('.phrase-card').classList.remove('learned');
                    btn.classList.remove('btn-green');
                }
            }
        });
}

function openStudyEntry(day) {
    currentStudyDay = day;
    document.getElementById('modal-day-title').textContent = '\\U0001f4d6 ' + day + ' Study Entry';
    document.getElementById('modal-passage').value = '';
    document.getElementById('modal-insight').value = '';
    document.getElementById('modal-application').value = '';
    document.getElementById('modal-completed').checked = false;
    document.getElementById('study-modal').classList.add('active');
}

function closeStudyModal() {
    document.getElementById('study-modal').classList.remove('active');
}

function saveStudyEntry() {
    const passage = document.getElementById('modal-passage').value.trim();
    const insight = document.getElementById('modal-insight').value.trim();
    const application = document.getElementById('modal-application').value.trim();
    const completed = document.getElementById('modal-completed').checked;
    
    fetch('/study-log', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({day: currentStudyDay, passage: passage, insight: insight, application: application, completed: completed})
    })
    .then(r => r.json())
    .then(d => { if (d.success) location.reload(); })
    .catch(() => location.reload());
}

// Initialize - show first category on load
document.addEventListener('DOMContentLoaded', function() {{
    const firstCat = document.querySelector('.phrase-list');
    if (firstCat) firstCat.style.display = 'block';
}});
</script>
</body>
</html>"""

        # Replace {CATEGORIES} with actual category HTML
        categories_html = self._build_categories_html(active_phrases, learned_list)
        html = html.replace("{CATEGORIES}", categories_html)
        return html

    def _build_categories_html(self, active_phrases, learned_list):
        """Build the category grid HTML"""
        blocks = []
        
        for cat_id, category in active_phrases.items():
            name = category["name"]
            icon = category.get("icon", "\\U0001f4cb")
            phrases = category["phrases"]
            cat_learned = sum(1 for p in phrases if p.get("english", "") in learned_list)
            cat_total = len(phrases)
            cat_pct = int((cat_learned / cat_total) * 100) if cat_total > 0 else 0
            
            blocks.append(('        <div class="category-card" onclick="toggleCategory(\'' + cat_id + '\')">\n' +
                '<div class="category-header">\n' +
                '    <div class="category-icon">' + icon + '</div>\n' +
                '    <div>\n' +
                '        <div class="category-title">' + name + '</div>\n' +
                '        <div class="category-count">' + str(cat_learned) + ' / ' + str(cat_total) + ' (' + str(cat_pct) + '%) learned</div>
                </div>
            </div>
            <div class="phrase-list" id="phrases-{cat_id}">''')
            
            for p in phrases:
                p_id = p.get("english", "")
                is_learned = p_id in learned_list
                cls = " learned" if is_learned else ""
                btn = "\\u2705 Learned" if is_learned else "\\u2B1C Mark Learned"
                bcl = "btn-green" if is_learned else ""
                
                ch_word = p.get("chinese", p.get("spanish", ""))
                
                blocks.append(f'''                <div class="phrase-card{cls}">
                    <div class="phrase-english">{p.get("english","")}</div>
                    <div class="phrase-chinese">{ch_word}</div>
                    <div class="phrase-pinyin">{p.get("pinyin","")}</div>
                    <div class="phrase-meaning">{p.get("meaning","")}</div>
                    <div class="phrase-sounds">"Literal": {p.get("sounds_like","")}</div>
                    <div class="phrase-actions">
                        <button class="btn reveal-btn" onclick="this.previousElementSibling.previousElementSibling.style.color='#4CAF50'">\\U0001f441\\ufe0f</button>
                        <button class="btn {bcl}" onclick="toggleLearned('{p_id}', this)">{btn}</button>
                    </div>
                </div>''')
            
            blocks.append('            </div>\n        </div>')
        
        return "\\n".join(blocks)
'''

if not append_code(partB):
    sys.exit(1)
    sys.exit(1)
