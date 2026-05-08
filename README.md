# ⚖️ Balance App — Growth & Study

> **Language Learning + Spiritual Study + Progress Tracking — One Single-File Web App**

A self-contained, single-file Python web application that combines Chinese language learning, Spanish phrase practice, JW.org daily text integration, and structured spiritual study into an interactive dashboard served from your local machine.

---

## ✨ Features

### 🇨🇳 Chinese Language Learning
- **98 essential expressions** across 8 categories (Greetings, Daily Life, Food, Directions, Shopping, Time, Relationships, Emergency)
- Each phrase includes: English, Chinese characters, Pinyin, meaning, and pronunciation guide
- Interactive flashcard-style study mode
- Multiple-choice quizzes with instant feedback
- Progress tracking per category

### 🇪🇸 Spanish Phrase Library
- **50 foundational Spanish phrases** with English translations
- Browse and study mode
- Integrated into the same dashboard

### 🕊️ Daily Text (JW.org)
- Fetches the daily Bible text from JW.org Watchtower Online Library
- Displays the scripture, commentary, and cross-references
- Refreshes automatically each day

### 📊 Study Framework
- **4-question spiritual study protocol:**
  1. What does this text tell me about Jehovah?
  2. What can I learn from this account?
  3. Context & those present
  4. How can I apply it?
- Daily study log with date-stamped entries
- Progress tracking saved to disk

### 📈 Dashboard
- Color-coded progress bars per category
- Daily streak tracking
- Study history with timestamps
- Last updated indicator

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Internet connection (for daily text fetch)

### Run

```bash
cd balance-app
python3 chinese_app.py
```

Or use the launcher script:

```bash
bash scripts/launch.sh
```

The app starts on **http://localhost:8080** and opens automatically in your browser.

### Auto-Launch (with systemd)

```bash
# Create a systemd service file
sudo nano /etc/systemd/system/balance-app.service
```

```ini
[Unit]
Description=Balance App - Growth & Study
After=network.target

[Service]
Type=simple
User=hamed
WorkingDirectory=/home/hamed/.openclaw/workspace/balance-app
ExecStart=/usr/bin/python3 /home/hamed/.openclaw/workspace/balance-app/chinese_app.py
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable balance-app
sudo systemctl start balance-app
```

---

## 🗂️ Project Structure

```
balance-app/
├── chinese_app.py              # Main application (single-file Python server)
├── templates/
│   └── app.html                # HTML template with embedded CSS/JS
├── data/
│   ├── progress.json           # User progress data (auto-generated)
│   ├── study_log.json          # Daily study log entries (auto-generated)
│   └── spanish_phrases.json    # Spanish phrase library
├── scripts/
│   └── launch.sh               # Convenience launcher script
├── docs/
│   └── weekly-study-framework.md  # Weekly study protocol & Bible reading plan
├── README.md                   # This file
└── LICENSE                     # License file
```

### Work-in-Progress Files (safe to delete)

The following files were intermediate build artifacts and are **not required** at runtime:

- `chinese_app.py.bak`, `chinese_app.py.wip` — backup/working copies
- `appender.py`, `restored_source.py` — build helpers
- `write_*.py` (write_final, write_last, write_part2, write_part3, write_part3a, write_remaining) — incremental build scripts
- `__pycache__/` — Python bytecode cache (auto-generated)

---

## 🎯 How It Works

### Study Flow
1. **Opens** on the daily text from JW.org
2. **Browse** categories of Chinese phrases
3. **Quiz** mode tests your knowledge (Chinese → English or English → Chinese)
4. **Log** your daily spiritual study with the 4-question framework
5. **Track** progress across all categories with visual bars

### Daily Text Refresh
The app attempts to fetch the current day's text from `wol.jw.org` on startup. If the fetch fails (no internet, site blocked), it falls back to a default stored text. The text updates once per day.

### Persistence
- `data/progress.json` — stores completion percentage per category
- `data/study_log.json` — stores dated study entries
- Both files are created automatically on first run

---

## 🌐 Deployment

### Behind a Reverse Proxy (nginx)

```nginx
server {
    listen 80;
    server_name balance.local;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Port Configuration
Edit `self.port = 8080` in `chinese_app.py` (line ~30) to change the port.

---

## 🔧 Customization

### Adding Chinese Phrases
Edit the `_build_chinese_phrases()` method in `chinese_app.py`. Each phrase follows this structure:

```python
{
    "english": "Hello",
    "chinese": "你好",
    "pinyin": "Nǐ hǎo",
    "meaning": "Hello",
    "sounds_like": "Knee how"
}
```

### Adding Spanish Phrases
Edit `data/spanish_phrases.json`.

### Changing the Study Questions
The 4-question framework is in `docs/weekly-study-framework.md`. The HTML template embeds these in the study log section of `templates/app.html`.

---

## 🧪 Technical Overview

- **Server:** Python `http.server` with `socketserver.ThreadingTCPServer`
- **Template:** Single HTML file with inline CSS (Tailwind-like utility classes) and vanilla JavaScript
- **Data:** JSON files on disk (no database required)
- **External calls:** HTTPS GET to `wol.jw.org` for daily text
- **Port:** 8080 (configurable)

The entire application is designed to be **simple, reliable, and self-contained** — the Toyota philosophy of "everyone knows how to use it."

---

## 📄 License

This project is part of the **Avontade People Development Systems** ecosystem. All rights reserved.

---

## 🙏 Credits

- **JW.org** — Watchtower Online Library for daily scripture content
- **Avontade People Development Systems** — Vision and methodology
- **Hamede Alí** — Weekly Bible study framework and 4-question protocol

---

*"All work and no play + pray is a dead end."*
