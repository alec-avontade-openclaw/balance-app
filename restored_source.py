
# === STRING 0 (102 chars) ===

Chinese Language Web App - Brilliant Single File
100 Essential Expressions with Interactive Learning


# === STRING 1 (1175 chars) ===
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Balance App - 100 Essential Expressions</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            font-family: -apple-system, sans-serif;
            background: #0a0a0a;
            color: #fff;
            margin: 0;
            padding: 20px;
            max-width: 1200px;
            margin: 0 auto;
        }
        .header {
            text-align: center;
            padding: 30px 0;
            border-bottom: 1px solid #333;
            margin-bottom: 30px;
        }
        h1 {
            font-size: 2.5rem;
            font-weight: 300;
            color: #fff;
        }
        h1 span {
            color: #e10600;
        }
        .progress-bar {
            background: #333;
            height: 10px;
            border-radius: 5px;
            margin: 20px auto;
            width: 80%;
            max-width: 500px;
            overflow: hidden;
        }
        .progress-fill {
            background: #e10600;
            height: 100%;
            width: 

# === STRING 2 (7456 chars) ===
%;
            transition: width 0.3s ease;
        }
        .progress-text {
            color: #aaa;
            font-size: 0.9rem;
            margin-top: 10px;
        }
        .categories {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        .category-card {
            background: #1a1a1a;
            border-radius: 8px;
            padding: 20px;
            cursor: pointer;
            transition: transform 0.2s, background 0.2s;
            border: 1px solid #333;
        }
        .category-card:hover {
            transform: translateY(-2px);
            background: #222;
            border-color: #e10600;
        }
        .category-header {
            display: flex;
            align-items: center;
            margin-bottom: 15px;
        }
        .category-icon {
            font-size: 1.5rem;
            margin-right: 10px;
        }
        .category-title {
            font-size: 1.2rem;
            font-weight: 600;
        }
        .category-count {
            color: #888;
            font-size: 0.9rem;
            margin-top: 5px;
        }
        .phrase-list {
            display: none;
            margin-top: 20px;
        }
        .phrase-card {
            background: #222;
            border-radius: 6px;
            padding: 15px;
            margin-bottom: 10px;
            border-left: 3px solid #333;
            transition: all 0.3s ease;
        }
        .phrase-card.learned {
            border-left-color: #4CAF50;
            opacity: 0.8;
        }
        .phrase-english {
            font-weight: 600;
            margin-bottom: 5px;
            color: #fff;
        }
        .phrase-chinese {
            font-size: 1.2rem;
            margin-bottom: 5px;
            color: #fff;
        }
        .phrase-pinyin {
            color: #e10600;
            font-style: italic;
            margin-bottom: 5px;
        }
        .phrase-meaning {
            color: #aaa;
            margin-bottom: 5px;
        }
        .phrase-sounds {
            color: #888;
            font-size: 0.9rem;
            font-style: italic;
        }
        .phrase-actions {
            margin-top: 10px;
            display: flex;
            gap: 10px;
        }
        .btn {
            background: #333;
            color: white;
            border: none;
            padding: 5px 10px;
            border-radius: 4px;
            cursor: pointer;
            font-size: 0.8rem;
        }
        .btn:hover {
            background: #444;
        }
        .btn-learned {
            background: #4CAF50;
        }
        .search-box {
            background: #1a1a1a;
            border: 1px solid #333;
            border-radius: 8px;
            padding: 15px;
            margin-bottom: 20px;
            display: flex;
            gap: 10px;
        }
        .search-input {
            flex: 1;
            background: transparent;
            border: 1px solid #444;
            border-radius: 4px;
            padding: 10px;
            color: white;
            font-size: 1rem;
        }
        .search-input:focus {
            outline: none;
            border-color: #e10600;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }
        .stat-card {
            background: #1a1a1a;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
            border: 1px solid #333;
        }
        .stat-number {
            font-size: 2rem;
            font-weight: bold;
            color: #e10600;
            margin-bottom: 5px;
        }
        .stat-label {
            color: #aaa;
            font-size: 0.9rem;
        }
        .footer {
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 1px solid #333;
            color: #666;
        }
        .age-focus {
            background: #222;
            border-radius: 8px;
            padding: 20px;
            margin: 20px 0;
            border-left: 4px solid #e10600;
        }
        .age-focus h3 {
            color: #e10600;
            margin-top: 0;
        }
        .hidden {
            display: none;
        }
        .reveal-btn {
            background: #e10600;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 4px;
            cursor: pointer;
            margin-top: 10px;
        }
        .spiritual-block {
            background: linear-gradient(135deg, #1a2a1a, #222);
            border-radius: 8px;
            padding: 20px;
            margin: 20px 0;
            border-left: 4px solid #4CAF50;
        }
        .spiritual-block h3 {
            color: #4CAF50;
            margin-top: 0;
        }
        .language-switch {
            text-align: center;
            margin: 20px 0;
            display: flex;
            gap: 10px;
            justify-content: center;
        }
        .btn-active {
            background: #e10600 !important;
            border: 1px solid #ff4444 !important;
        }
        @media (max-width: 600px) {
            body {
                padding: 10px;
            }
            h1 {
                font-size: 1.4rem;
            }
            .categories {
                grid-template-columns: 1fr;
                gap: 10px;
            }
            .category-card {
                padding: 12px;
            }
            .category-icon {
                font-size: 1.2rem;
            }
            .category-title {
                font-size: 1rem;
            }
            .phrase-card {
                padding: 10px;
            }
            .phrase-english {
                font-size: 0.9rem;
            }
            .phrase-chinese {
                font-size: 1rem;
            }
            .phrase-pinyin {
                font-size: 0.85rem;
            }
            .phrase-sounds {
                font-size: 0.8rem;
            }
            .stats {
                grid-template-columns: repeat(2, 1fr);
                gap: 8px;
            }
            .stat-card {
                padding: 10px;
            }
            .stat-number {
                font-size: 1.4rem;
            }
            .language-switch {
                flex-wrap: wrap;
                gap: 6px;
            }
            .language-switch .btn {
                font-size: 0.8rem;
                padding: 8px 12px;
                flex: 1;
            }
            .search-box {
                flex-direction: column;
                gap: 6px;
            }
            .search-input {
                font-size: 0.9rem;
                padding: 8px;
            }
            .header {
                padding: 15px 0;
                margin-bottom: 15px;
            }
            .progress-bar {
                height: 8px;
                margin: 12px auto;
            }
            .progress-text {
                font-size: 0.75rem;
            }
            .spiritual-block,
            .age-focus {
                padding: 12px;
            }
            .footer {
                font-size: 0.8rem;
            }
        }
    </style>
</head>
<body>
    <div class="header">
            <h1>

# === STRING 3 (158 chars) ===
</p>
        
        <div class="progress-bar">
            <div class="progress-fill"></div>
        </div>
        <div class="progress-text">
            

# === STRING 4 (127 chars) ===
%)
        </div>
    </div>
    
    <div class="stats">
        <div class="stat-card">
            <div class="stat-number">

# === STRING 5 (147 chars) ===
</div>
            <div class="stat-label">Total Phrases</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">

# === STRING 6 (141 chars) ===
</div>
            <div class="stat-label">Learned</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">

# === STRING 7 (142 chars) ===
</div>
            <div class="stat-label">To Learn</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">

# === STRING 8 (549 chars) ===
</div>
            <div class="stat-label">Day Streak</div>
        </div>
    </div>
    
    <div class="search-box">
        <input type="text" class="search-input" placeholder="Search phrases..." id="searchInput">
        <button class="btn" onclick="searchPhrases()">Search</button>
        <button class="btn" onclick="resetSearch()">Reset</button>
    </div>
    
    <div class="spiritual-block">
        <h3>🕊️ Daily Spiritual Study</h3>
        <p><strong>This Week (May 4-10):</strong> Isaiah 58-59</p>
        <p><strong>Focus:</strong> 

# === STRING 9 (515 chars) ===
</p>
        <p><em>"All work and no play + pray is a dead end." — Hamede</em></p>
        <p style="margin-top:10px;"><a href="/study" target="_blank" style="color:#4CAF50;text-decoration:underline;font-weight:bold;">📖 Open Full Study Guide →</a></p>
    </div>
    
    <div class="language-switch">
        <button class="btn" onclick="switchLanguage('chinese')">🇨🇳 Chinese</button>
        <button class="btn" onclick="switchLanguage('spanish')">🇪🇸 Spanish</button>
    </div>
    
    <div class="categories">


# === STRING 10 (204 chars) ===
</div>
                    <div class="phrase-actions">
                        <button class="btn reveal-btn" onclick="revealTranslation(this)">Reveal</button>
                        <button class="btn 

# === STRING 11 (787 chars) ===
</p>
        <p>Interactive learning • Progress tracking • Brilliant single-file design</p>
        <p>Growth and Balance - "Learn" component implemented 🦞</p>
    </div>
    
    <script>
        // Category toggling
        function toggleCategory(catId) {
            const phraseList = document.getElementById(catId + '-phrases');
            phraseList.style.display = phraseList.style.display === 'block' ? 'none' : 'block';
        }
        
        // Mark phrase as learned
        function toggleLearned(phraseEnglish, button) {
            fetch('/toggle-learned', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    phrase: phraseEnglish,
                    language: '

# === STRING 12 (3396 chars) ===
'
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    const card = button.closest('.phrase-card');
                    card.classList.toggle('learned');
                    button.textContent = card.classList.contains('learned') ? '✓ Learned' : 'Mark Learned';
                    button.classList.toggle('btn-learned');
                    updateProgress();
                }
            });
        }
        
        // Reveal translation
        function revealTranslation(button) {
            const card = button.closest('.phrase-card');
            card.style.background = '#2a2a2a';
            setTimeout(() => card.style.background = '', 1000);
        }
        
        // Reload page when switching language
        function switchLanguage(lang) {
            fetch('/switch-language', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({language: lang})
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    location.reload();
                }
            });
        }
        
        // Search functionality
        function searchPhrases() {
            const searchTerm = document.getElementById('searchInput').value.toLowerCase();
            const cards = document.querySelectorAll('.phrase-card');
            
            cards.forEach(card => {
                const text = card.textContent.toLowerCase();
                card.style.display = text.includes(searchTerm) ? 'block' : 'none';
            });
            
            // Show all categories when searching
            document.querySelectorAll('.phrase-list').forEach(list => {
                list.style.display = 'block';
            });
        }
        
        function resetSearch() {
            document.getElementById('searchInput').value = '';
            document.querySelectorAll('.phrase-card').forEach(card => {
                card.style.display = 'block';
            });
            document.querySelectorAll('.phrase-list').forEach(list => {
                list.style.display = 'none';
            });
        }
        
        // Update progress display
        function updateProgress() {
            fetch('/progress')
                .then(response => response.json())
                .then(data => {
                    document.querySelector('.progress-fill').style.width = data.percent + '%';
                    document.querySelector('.progress-text').textContent = 
                        data.learned + '/' + data.total + ' phrases learned (' + data.percent + '%)';
                    document.querySelectorAll('.stat-card')[1].querySelector('.stat-number').textContent = data.learned;
                    document.querySelectorAll('.stat-card')[2].querySelector('.stat-number').textContent = data.total - data.learned;
                });
        }
        
        // Auto-save progress every 30 seconds
        setInterval(() => {
            fetch('/save-progress');
        }, 30000);
        
        // Initialize - show first category
        document.addEventListener('DOMContentLoaded', () => {
            toggleCategory('greetings');
        });
    </script>
</body>
</html>

# === STRING 13 (7573 chars) ===
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Weekly Bible Study — Balance App</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: -apple-system, sans-serif;
            background: #0a0a0a;
            color: #e0e0e0;
            margin: 0;
            padding: 20px;
            max-width: 800px;
            margin: 0 auto;
            line-height: 1.7;
        }
        h1 { color: #4CAF50; font-weight: 300; font-size: 2rem; text-align: center; border-bottom: 2px solid #333; padding-bottom: 15px; }
        h2 { color: #4CAF50; margin-top: 30px; border-left: 3px solid #4CAF50; padding-left: 12px; }
        h3 { color: #ccc; margin-top: 25px; }
        .section { background: #111; border-radius: 8px; padding: 15px 20px; margin: 15px 0; border-left: 4px solid #4CAF50; }
        .section h3 { color: #4CAF50; margin-top: 0; }
        .study-card { background: #1a1a1a; border-radius: 6px; padding: 12px 16px; margin: 10px 0; }
        .study-card strong { color: #ffaa00; }
        .method-card { background: #162; border-radius: 6px; padding: 12px 16px; margin: 10px 0; border-left: 3px solid #4CAF50; }
        .method-card h4 { color: #4CAF50; margin: 0 0 5px 0; }
        .method-card p { margin: 2px 0; color: #bbb; font-size: 0.9rem; }
        .log-table { width: 100%; border-collapse: collapse; margin: 15px 0; }
        .log-table th { background: #222; color: #4CAF50; padding: 8px; text-align: left; border-bottom: 2px solid #4CAF50; }
        .log-table td { padding: 8px; border-bottom: 1px solid #333; color: #999; }
        .log-table tr:hover td { background: #1a1a1a; }
        .links { margin: 20px 0; }
        .links a { display: inline-block; background: #1a2a1a; color: #4CAF50; padding: 8px 14px; border-radius: 4px; text-decoration: none; margin: 4px; font-size: 0.9rem; }
        .links a:hover { background: #2a3a2a; }
        .footer { text-align: center; margin-top: 40px; padding-top: 20px; border-top: 1px solid #333; color: #666; font-size: 0.85rem; }
        .back-link { display: block; text-align: center; margin: 20px 0; }
        .back-link a { color: #888; text-decoration: none; font-size: 0.9rem; }
        .back-link a:hover { color: #4CAF50; }
        .daily-log-note { color: #777; font-style: italic; font-size: 0.85rem; text-align: center; }
        @media (max-width: 600px) {
            body { padding: 10px; }
            h1 { font-size: 1.5rem; }
            .section { padding: 10px 14px; }
        }
    </style>
</head>
<body>
    <h1>🕊️ Weekly Bible Study</h1>
    <p style="text-align:center;color:#888;">May 4-10, 2026 • Isaiah 58-59</p>
    
    <p style="text-align:center;color:#aaa;font-style:italic;">"All work and no play + pray is a dead end." — Hamede</p>
    
    <div class="back-link">
        <a href="/">← Back to Balance App</a>
    </div>
    
    <h2>📋 The Four Study Questions</h2>
    
    <div class="method-card">
        <h4>1️⃣ What Does This Text Tell Me About Jehovah?</h4>
        <p>See the Creator, not just the lesson. What quality of His is highlighted?</p>
    </div>
    <div class="method-card">
        <h4>2️⃣ What Can I Learn From This Account?</h4>
        <p>Extract timeless principles. What did they do right or wrong?</p>
    </div>
    <div class="method-card">
        <h4>3️⃣ Context & Those Present</h4>
        <p>Understand the setting. Who, when, where, why was this needed?</p>
    </div>
    <div class="method-card">
        <h4>4️⃣ How Can I Apply It?</h4>
        <p>Make it personal. What specific change or action step today?</p>
    </div>
    
    <h2>📖 This Week: Isaiah 58-59</h2>
    
    <h3>Isaiah 58 — True Fasting vs. False Worship</h3>
    <div class="section">
        <div class="study-card"><strong>1️⃣ What about Jehovah?</strong> — He sees the heart, not just the ritual. He values mercy over sacrifice.</div>
        <div class="study-card"><strong>2️⃣ What can I learn?</strong> — Religious routines mean nothing if my heart isn''t right. Selfish "spirituality" is an oxymoron.</div>
        <div class="study-card"><strong>3️⃣ Context</strong> — Post-exile Israel. Performing rituals but living selfishly. Looked for God daily but ignored the oppressed.</div>
        <div class="study-card"><strong>4️⃣ How to apply?</strong> — Check motives. Am I serving others or just going through motions? Help someone today.</div>
    </div>
    
    <h3>Isaiah 59 — Sin That Separates</h3>
    <div class="section">
        <div class="study-card"><strong>1️⃣ What about Jehovah?</strong> — His hand is not too short to save. The problem is never on His side.</div>
        <div class="study-card"><strong>2️⃣ What can I learn?</strong> — Sin creates separation — not because He moves, but because I do. Confession is the bridge.</div>
        <div class="study-card"><strong>3️⃣ Context</strong> — Moral decay of the nation. "Keep growling like bears" (v.11) — restless, unsatisfied craving. People blame God but the problem is their choices.</div>
        <div class="study-card"><strong>4️⃣ How to apply?</strong> — When distant from Jehovah, don''t blame circumstances. Examine my own heart. What unconfessed sin is creating distance?</div>
    </div>
    
    <h2>📅 Meeting Workbook Sections</h2>
    
    <div class="section">
        <p><strong>🎤 Treasures From God''s Word</strong><br>
        Scriptures: Isaiah 58:1-5; 59:11<br>
        <em>Why did the Israelites miss out on Jehovah''s blessing?</em> — Empty ritual. Fasted but exploited workers.</p>
        
        <p><strong>🚪 Apply Yourself to the Field Ministry</strong><br>
        Using tracts to start conversations (House to House). <em>Proverbs 11:25; Romans 12:13</em></p>
        
        <p><strong>🏠 Living as Christians</strong><br>
        • Showing hospitality (Isa 58:7-9)<br>
        • Putting spiritual things first (Isa 58:13, 14)<br>
        • Trusting Jehovah will care for you (Isa 59:1)</p>
    </div>
    
    <h2>📆 Daily Spiritual Study Log</h2>
    <p class="daily-log-note">Fill in each day as you study</p>
    <table class="log-table">
        <tr><th>Day</th><th>Passage Read</th><th>Key Insight</th><th>Application</th></tr>
        <tr><td>Mon</td><td></td><td></td><td></td></tr>
        <tr><td>Tue</td><td></td><td></td><td></td></tr>
        <tr><td>Wed</td><td></td><td></td><td></td></tr>
        <tr><td>Thu</td><td></td><td></td><td></td></tr>
        <tr><td>Fri</td><td></td><td></td><td></td></tr>
        <tr><td>Sat</td><td></td><td></td><td></td></tr>
        <tr><td>Sun</td><td></td><td></td><td></td></tr>
    </table>
    
    <h2>🔗 Quick Links</h2>
    <div class="links">
        <a href="https://www.jw.org/en/library/bible/nwt/books/isaiah/58/" target="_blank">📖 Isaiah 58 (NWT)</a>
        <a href="https://www.jw.org/en/library/bible/nwt/books/isaiah/59/" target="_blank">📖 Isaiah 59 (NWT)</a>
        <a href="https://www.jw.org/en/library/bible/study-bible/books/isaiah/58/" target="_blank">📖 Study Bible</a>
        <a href="https://www.jw.org/en/library/dramatic-bible-readings/" target="_blank">🎧 Dramatic Reading</a>
        <a href="https://www.jw.org/en/library/jw-meeting-workbook/may-june-2026-mwb/" target="_blank">📅 Meeting Workbook</a>
    </div>
    
    <div class="footer">
        <p>Balance App — Weekly Bible Study Framework</p>
        <p>Growth & Balance 🕊️</p>
        <p><a href="/" style="color:#666;">← Back to Language App</a></p>
    </div>
</body>
</html>
