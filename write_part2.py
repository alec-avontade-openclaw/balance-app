#!/usr/bin/env python3
"""Write the remaining Balance App code (methods + server)."""
import json, os, re, socket, sys, threading
from datetime import datetime

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(SCRIPT_DIR, "chinese_app.py")

def append_code(code):
    with open(TARGET, 'a') as f:
        f.write(code)
    # Verify syntax
    import py_compile
    try:
        py_compile.compile(TARGET, doraise=True)
        print(f"SYNTAX OK - appended {len(code)} chars")
    except py_compile.PyCompileError as e:
        print(f"SYNTAX ERROR after append: {e}")
        # Print what we added around the error
        lines = code.split('\n')
        print(f"Appended {len(lines)} lines")
        sys.exit(1)

# ============================================================
# REMAINING METHODS
# ============================================================

remaining_methods = '''

    def _fetch_jw_content(self):
        """Fetch daily text from JW.org (non-blocking, thread)"""
        def fetch():
            try:
                socket.setdefaulttimeout(5)
                req = urllib.request.Request(
                    "https://www.jw.org/en/",
                    headers={"User-Agent": "Mozilla/5.0 (Balance App; Growth & Study)"}
                )
                with urllib.request.urlopen(req, timeout=5) as resp:
                    html = resp.read().decode()
                    texts = re.findall(r'class="[^"]*daily[^"]*"[^>]*>([^<]+)', html, re.I)
                    if texts:
                        self.daily_text = texts[0].strip()
                    verses = re.findall(r'class="[^"]*bible[^"]*"[^>]*>([^<]+)', html, re.I)
                    if verses and not self.daily_text:
                        self.daily_text = verses[0].strip()
            except Exception:
                pass
        
        self.daily_text = "Isaiah 58-59 — This week's Bible reading"
        t = threading.Thread(target=fetch, daemon=True)
        t.start()
    
    def _load_spanish_data(self):
        """Load Spanish phrases from data file"""
        path = os.path.join(self.data_dir, "spanish_phrases.json")
        try:
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
        except:
            pass
        return {}
    
    def get_active_phrases(self):
        if self.current_language == "spanish" and self.spanish_data:
            return self.spanish_data
        return self.phrases
    
    def load_progress(self):
        """Load learning progress"""
        try:
            path = os.path.join(self.data_dir, "progress.json")
            if os.path.exists(path):
                with open(path, "r") as f:
                    return json.load(f)
        except:
            pass
        return {"learned": [], "last_studied": None, "streak": 0, "language": {}}
    
    def save_progress(self):
        """Save learning progress"""
        try:
            path = os.path.join(self.data_dir, "progress.json")
            with open(path, "w") as f:
                json.dump(self.progress, f)
        except:
            pass
    
    def load_study_log(self):
        """Load the weekly study log"""
        try:
            path = os.path.join(self.data_dir, "study_log.json")
            if os.path.exists(path):
                with open(path, "r") as f:
                    return json.load(f)
        except:
            pass
        return {
            "week_start": "2026-05-04",
            "week_end": "2026-05-10",
            "daily": {},
            "notes": ""
        }
    
    def save_study_log(self):
        """Save the weekly study log"""
        try:
            path = os.path.join(self.data_dir, "study_log.json")
            with open(path, "w") as f:
                json.dump(self.study_log, f)
        except:
            pass
'''

append_code(remaining_methods)
print("Helper methods written successfully")
