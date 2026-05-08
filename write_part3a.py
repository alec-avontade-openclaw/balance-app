#!/usr/bin/env python3
"""Write generate_html + _build_categories_html + server code."""
import json, os, sys, py_compile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(SCRIPT_DIR, "chinese_app.py")

def append_code(code):
    with open(TARGET, 'a') as f:
        f.write(code)
    try:
        py_compile.compile(TARGET, doraise=True)
        print("SYNTAX OK")
        return True
    except py_compile.PyCompileError as e:
        print(f"SYNTAX ERROR: {e}")
        return False

code = '''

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
            rc = 'class="study-done"' if completed else ""
            study_rows += """<tr {} onclick="openStudyEntry('{}')">
                <td class="day-col">{} {}</td>
                <td class="passage-col">{}</td>
                <td class="insight-col">{}</td>
                <td class="apply-col">{}</td>
            </tr>""".format(rc, day, icon, day,
                passage if passage else "\\u2014",
                insight if insight else "\\u2014",
                application if application else "\\u2014")
        
        completed_days = sum(1 for d in week_days if study.get("daily", {}).get(d, {}).get("completed", False))
        
        # Build the complete HTML
        html = self._html_header(lang_flag, lang_display, now, progress_percent, learned_count, total_phrases, to_learn, streak)
        html += self._html_language_content(learned_count, total_phrases, progress_percent, to_learn, streak, lang_flag)
        categories_html = self._build_categories_html(active_phrases, learned_list)
        html = html.replace("{CATEGORIES}", categories_html)
        html += self._html_study_tab(study, week_days, study_rows, completed_days)
        html += self._html_modal_and_scripts()
        return html
    
    def _html_header(self, lang_flag, lang_display, now, pct, lc, tp, tl, streak):
        return """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Balance App - 100 Essential Expressions</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <style>
        * { box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background: #0a0a0a; color: #fff; margin: 0; padding: 20px; }
        .app-container { max-width: 960px; margin: 0 auto; }
        .tab-bar { display: flex; background: #111; border-radius: 10px; overflow: hidden; margin-bottom: 20px; border: 1px solid #222; }
        .tab-btn { flex: 1; padding: 12px 8px; text-align: center; cursor: pointer; color: #666; font-size: 0.9rem; border: none; background: transparent; transition: all 0.2s; font-weight: 500; }
        .tab-btn.active { background: #1a1a1a; color: #fff; border-bottom: 2px solid #e10600; }
        .tab-btn:hover { color: #ccc; }
        .tab-content { display: none; }
        .tab-content.active { display: block; }
        .header { text-align: center; padding: 25px 0; border-bottom: 1px solid #333; margin-bottom: 25px; }
        h1 { font-size: 2.5rem; font-weight: 300; color: #fff; margin: 0; }
        h1 span { color: #e10600; }
        .subtitle { color: #888; font-size: 0.9rem; margin: 5px 0 0 0; }
        .progress-bar { background: #333; height: 10px; border-radius: 5px; margin: 15px auto; width: 80%; max-width: 400px; overflow: hidden; }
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
        .study-header { text-align: center; padding: 20px 0; border-bottom: 1px solid #333; margin-bottom: 20px; }
        .study-header h1 { font-size: 1.8rem; }
        .study-card { background: #1a1a1a; border-radius: 8px; padding: 16px; border: 1px solid #333; margin-bottom: 15px; }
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
        .modal-overlay { display: none; position: fixed; top: 0; left: 0; right: 0; bottom: 0; background: rgba(0,0,0,0.7); z-index: 100; align-items: center; justify-content: center; }
        .modal-overlay.active { display: flex; }
        .modal-content { background: #1a1a1a; border: 1px solid #333; border-radius: 10px; padding: 20px; max-width: 500px; width: 90%; max-height: 80vh; overflow-y: auto; }
        .modal-content h2 { margin: 0 0 15px 0; font-size: 1.2rem; }
        .modal-content label { color: #888; font-size: 0.85rem; display: block; margin-top: 10px; }
        .modal-content input, .modal-content textarea { width: 100%; padding: 8px; background: #222; border: 1px solid #444; border-radius: 4px; color: white; font-size: 0.9rem; margin-top: 4px; }
        .modal-content textarea { min-height: 60px; resize: vertical; }
        .modal-actions { display: flex; gap: 8px; margin-top: 15px; justify-content: flex-end; }
        @media (max-width: 600px) { body { padding: 10px; } h1 { font-size: 1.5rem; } .stats { grid-template-columns: repeat(2, 1fr); gap: 8px; } .categories { grid-template-columns: 1fr; gap: 10px; } .tab-btn { font-size: 0.8rem; padding: 10px 4px; } .study-table th, .study-table td { font-size: 0.75rem; padding: 6px 4px; } }
    </style>
</head>
<body>
<div class="app-container">
    <div class="tab-bar">
        <button class="tab-btn active" id="tab-lang-btn" onclick="switchTab('language')">\\U0001f310 Language</button>
        <button class="tab-btn" id="tab-study-btn" onclick="switchTab('study')">\\U0001f54a\\ufe0f Study</button>
    </div>
    <div class="tab-content active" id="tab-language">
        <div class="header">
            <h1>""" + lang_flag + " " + lang_display + """ <span>Language</span> App</h1>
            <p class="subtitle">Growth &amp; Balance \\u2022 Interactive Learning \\u2022 """ + now + """</p>
        </div>
        <div class="progress-bar"><div class="progress-fill" style="width:""" + str(pct) + """%;"></div></div>
        <div class="progress-text">""" + str(lc) + "/" + str(tp) + """ phrases learned (""" + str(pct) + """%)</div>
        <div class="stats">
            <div class="stat-card"><div class="stat-number">""" + str(tp) + """</div><div class="stat-label">Total Phrases</div></div>
            <div class="stat-card"><div class="stat-number">""" + str(lc) + """</div><div class="stat-label">Learned</div></div>
            <div class="stat-card"><div class="stat-number">""" + str(tl) + """</div><div class="stat-label">To Learn</div></div>
            <div class="stat-card"><div class="stat-number">""" + str(streak) + """</div><div class="stat-label">Day Streak</div></div>
        </div>
        <div class="search-box"><input type="text" class="search-input" id="searchInput" placeholder="Search phrases..." oninput="filterPhrases()"></div>
        <div class="spiritual-block">
            <h2>\\U0001f54a\\ufe0f Daily Text</h2>
            <p>""" + (self.daily_text or "Isaiah 58-59 \\u2014 This week's Bible reading") + """</p>
        </div>
        <div class="age-focus">
            <h3>\\U0001f4ac How to Ask Age in Chinese</h3>
            <p>"\\u4f60\\u591a\\u5927\\u4e86\\uff1f" (N\\u01d0 du\\u014d d\\u00e0 le?) \\u2014 Ask anyone.</p>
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

    def _html_language_content(self, lc, tp, pct, tl, streak, lang_flag):
        return "" # content already in header
'''

if not append_code(code):
    sys.exit(1)

print("Part A done - header and CSS written")
