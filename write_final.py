#!/usr/bin/env python3
"""Append generate_html and all remaining methods (uses template file)."""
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
        """Generate HTML app from template with study tab integration"""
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
            study_rows += (
                '<tr {} onclick="openStudyEntry(\\'"{}\\'")">'
                '<td class="day-col">{} {}</td>'
                '<td class="passage-col">{}</td>'
                '<td class="insight-col">{}</td>'
                '<td class="apply-col">{}</td></tr>'
            ).format(rc, day, icon, day,
                     passage if passage else "\\u2014",
                     insight if insight else "\\u2014",
                     application if application else "\\u2014")
        
        completed_days = sum(1 for d in week_days if study.get("daily", {}).get(d, {}).get("completed", False))
        completed_pct = int((completed_days / 7) * 100) if completed_days > 0 else 0
        
        # Build categories HTML
        categories_html = self._build_categories_html(active_phrases, learned_list)
        
        # Load template and fill placeholders
        try:
            template_dir = os.path.join(self.data_dir, os.pardir, "templates")
            template_path = os.path.join(template_dir, "app.html")
            with open(template_path, "r", encoding="utf-8") as f:
                html = f.read()
        except:
            return "<html><body><h1>Template not found. Run: python3 write_final.py</h1></body></html>"
        
        html = html.replace("LANG_FLAG", lang_flag)
        html = html.replace("LANG_DISPLAY", lang_display)
        html = html.replace("TIMESTAMP", now)
        html = html.replace("PCT", str(progress_percent))
        html = html.replace("TOTAL_PHRASES", str(total_phrases))
        html = html.replace("LEARNED_COUNT", str(learned_count))
        html = html.replace("TO_LEARN", str(to_learn))
        html = html.replace("STREAK", str(streak))
        html = html.replace("DAILY_TEXT", self.daily_text or "Isaiah 58-59 \\u2014 This week's Bible reading")
        html = html.replace("CATEGORIES_HTML", categories_html)
        html = html.replace("WEEK_START", study.get("week_start", "2026-05-04"))
        html = html.replace("WEEK_END", study.get("week_end", "2026-05-10"))
        html = html.replace("COMPLETED_DAYS", str(completed_days))
        html = html.replace("COMPLETED_PCT", str(completed_pct))
        html = html.replace("STUDY_ROWS", study_rows)
        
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
            
            blocks.append(
                '<div class="category-card" onclick="toggleCategory(\\'"{}\\'')">'
                '<div class="category-header">'
                '<div class="category-icon">{}</div><div>'
                '<div class="category-title">{}</div>'
                '<div class="category-count">{} / {} ({}%) learned</div></div></div>'
                '<div class="phrase-list" id="phrases-{}">'
            ).format(
                cat_id, icon, name,
                cat_learned, cat_total, cat_pct,
                cat_id
            )
            
            for p in phrases:
                p_id = p.get("english", "")
                is_learned = p_id in learned_list
                cls = " learned" if is_learned else ""
                btn = "\\u2705 Learned" if is_learned else "\\u2B1C Mark Learned"
                bcl = "btn-green" if is_learned else ""
                ch_word = p.get("chinese", p.get("spanish", ""))
                
                blocks.append(
                    '<div class="phrase-card{}">'
                    '<div class="phrase-english">{}</div>'
                    '<div class="phrase-chinese">{}</div>'
                    '<div class="phrase-pinyin">{}</div>'
                    '<div class="phrase-meaning">{}</div>'
                    '<div class="phrase-sounds">\\"Literal\\": {}</div>'
                    '<div class="phrase-actions">'
                    '<button class="btn reveal-btn" onclick="this.previousElementSibling.previousElementSibling.style.color=\'#4CAF50\'">\\U0001f441\\ufe0f</button>'
                    '<button class="btn {}" onclick="toggleLearned(\\'"{}\\'", this)">{}</button></div></div>'
                ).format(
                    cls,
                    p.get("english", ""),
                    ch_word,
                    p.get("pinyin", ""),
                    p.get("meaning", ""),
                    p.get("sounds_like", ""),
                    bcl, p_id, btn
                )
            
            blocks.append('</div></div>')
        
        return "\\n".join(blocks)

    def generate_study_guide(self):
        """Generate standalone study guide HTML page"""
        study = self.study_log
        week_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        completed_days = sum(1 for d in week_days if study.get("daily", {}).get(d, {}).get("completed", False))
        
        rows = ""
        for day in week_days:
            entry = study.get("daily", {}).get(day, {})
            icon = "\\u2705" if entry.get("completed") else "\\u2B1C"
            rows += (
                '<tr {}>'
                '<td class="day-col">{} {}</td>'
                '<td class="passage-col">{}</td>'
                '<td class="insight-col">{}</td>'
                '<td class="apply-col">{}</td></tr>'
            ).format(
                'class="study-done"' if entry.get("completed") else "",
                icon, day,
                entry.get("passage", "\\u2014"),
                entry.get("insight", "\\u2014"),
                entry.get("application", "\\u2014")
            )
        
        return """<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Weekly Bible Study</title>
<style>
    * { box-sizing: border-box; }
    body { font-family: -apple-system, sans-serif; background: #0a0a0a; color: #fff; margin: 0; padding: 20px; }
    .container { max-width: 800px; margin: 0 auto; }
    h1 { color: #4CAF50; }
    .card { background: #1a1a1a; border-radius: 8px; padding: 16px; margin: 12px 0; border: 1px solid #333; }
    .q { color: #e10600; font-weight: 600; }
    table { width: 100%; border-collapse: collapse; }
    th, td { padding: 8px; text-align: left; border-bottom: 1px solid #333; font-size: 0.85rem; }
    .study-done { opacity: 0.6; }
    .footer { color: #666; font-size: 0.8rem; margin-top: 30px; text-align: center; }
</style></head>
<body>
<div class="container">
    <h1>\\U0001f54a\\ufe0f Weekly Bible Study</h1>
    <p style="color:#888;">{} to {} \\u2022 Isaiah 58-59</p>
    <p>\\U0001f4cb {} of 7 days completed</p>
    <div class="card">
        <h3>This Week's Passage: Isaiah 58-59</h3>
        <p><strong>Theme:</strong> True Worship, Fasting, and Jehovah's Salvation</p>
        <p><strong>Key Verse:</strong> Isaiah 58:6-7</p>
        <h3>\\u2753 Study Questions</h3>
        <p><span class="q">1.</span> <strong>What Does This Text Tell Me About Jehovah?</strong></p>
        <p><span class="q">2.</span> <strong>How Can I Apply These Principles?</strong></p>
        <p><span class="q">3.</span> <strong>What Example Does This Set for Christians?</strong></p>
        <p><span class="q">4.</span> <strong>How Does This Strengthen My Hope?</strong></p>
    </div>
    <div class="card">
        <h3>Daily Study Log</h3>
        <table>
            <thead><tr><th>Day</th><th>Passage</th><th>Insight</th><th>Application</th></tr></thead>
            <tbody>{}</tbody>
        </table>
    </div>
    <div class="footer"><p>Growth and Balance \\u2022 Balance App</p></div>
</div>
</body></html>""".format(
            study.get("week_start", "2026-05-04"),
            study.get("week_end", "2026-05-10"),
            completed_days,
            rows
        )

    def start_server(self):
        """Start the web server - brilliant single file"""
        
        class ReuseTCPServer(socketserver.TCPServer):
            allow_reuse_address = True
        
        class AppHandler(http.server.SimpleHTTPRequestHandler):
            app = None
            
            def do_GET(self):
                if self.path.startswith("/switch-language"):
                    lang = "spanish" if "lang=spanish" in self.path else "chinese"
                    AppHandler.app.current_language = lang
                    AppHandler.app.progress.setdefault("language", {})
                    AppHandler.app.save_progress()
                    self._json({"success": True})
                elif self.path.startswith("/toggle-learned"):
                    from urllib.parse import parse_qs, urlparse
                    qs = parse_qs(urlparse(self.path).query)
                    phrase = qs.get("phrase", [""])[0]
                    if phrase:
                        app = AppHandler.app
                        lang = app.current_language
                        app.progress.setdefault("language", {}).setdefault(lang, [])
                        learned = app.progress["language"][lang]
                        if phrase in learned:
                            learned.remove(phrase)
                            is_learned = False
                        else:
                            learned.append(phrase)
                            is_learned = True
                        app.save_progress()
                        total = sum(len(c["phrases"]) for c in app.get_active_phrases().values())
                        pct = int((len(learned) / total) * 100) if total > 0 else 0
                        self._json({"success": True, "learned": is_learned, "count": len(learned), "total": total, "progress": pct})
                    else:
                        self._json({"success": False})
                elif self.path == "/study" or self.path == "/study/":
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Cache-Control", "no-cache")
                    self.end_headers()
                    self.wfile.write(AppHandler.app.generate_study_guide().encode("utf-8"))
                elif self.path.startswith("/study-log"):
                    self._json({"success": True, "log": AppHandler.app.study_log})
                elif self.path == "/progress":
                    self._json({"progress": AppHandler.app.progress})
                else:
                    html = AppHandler.app.generate_html()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Cache-Control", "no-cache")
                    self.end_headers()
                    self.wfile.write(html.encode("utf-8"))
            
            def do_POST(self):
                if self.path.startswith("/study-log"):
                    length = int(self.headers.get("Content-Length", 0))
                    if length > 0:
                        body = self.rfile.read(length).decode("utf-8")
                        data = json.loads(body)
                        app = AppHandler.app
                        day = data.get("day")
                        if day:
                            app.study_log.setdefault("daily", {})[day] = {
                                "passage": data.get("passage", ""),
                                "insight": data.get("insight", ""),
                                "application": data.get("application", ""),
                                "completed": data.get("completed", False)
                            }
                            app.save_study_log()
                            self._json({"success": True})
                        else:
                            self._json({"success": False, "error": "Missing day"})
                    else:
                        self._json({"success": False})
                else:
                    self._json({"success": False, "error": "Unknown endpoint"})
            
            def _json(self, data):
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps(data).encode("utf-8"))
            
            def log_message(self, format, *args):
                pass  # Suppress request logs
        
        AppHandler.app = self
        server = ReuseTCPServer(("0.0.0.0", self.port), AppHandler)
        print("\\U0001f310 Balance App started: http://localhost:{}".format(self.port))
        print("\\U0001f4cb Open in browser or press Ctrl+C to stop")
        print("")
        print("\\U0001f99c BALANCE SKILL ACTIVE:")
        print("  \\u2022 \\U0001f1e8\\U0001f1f3 Chinese: 98 phrases")
        print("  \\u2022 \\U0001f1ea\\U0001f1f8 Spanish: 50 phrases")
        print("  \\u2022 Switch between languages anytime")
        print("  \\u2022 Separate progress tracking per language")
        print("  \\u2022 \\U0001f54a\\ufe0f Study program: Isaiah 58-59")
        print("  \\u2022 Daily study log with 4-question method")
        print("  \\u2022 Interactive learning with search & reveal")
        print("  \\u2022 Daily streak tracking")
        print("")
        print("\\U0001f4da LEARNING FEATURES:")
        print("  \\u2022 English \\u2192 Chinese (Pinyin) \\u2192 Meaning")
        print("  \\u2022 'Sounds Like' pronunciation guide")
        print("  \\u2022 Mark phrases as learned")
        print("  \\u2022 Track daily streak")
        print("  \\u2022 Mobile responsive design")
        print("  \\u2022 Black/Red/White palette (as requested)")
        print("  \\u2022 Minimalist, clean interface")
        print("  \\u2022 Category-based organization")
        print("  \\u2022 Visual progress indicators")
        print("")
        print("============================================================")
        print("Balance App - Growth & Study")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\\nServer stopped.")
            server.server_close()


if __name__ == "__main__":
    app = BalanceApp()
    app.start_server()
'''

if not append_code(code):
    sys.exit(1)

print("Complete! File is ready.")
