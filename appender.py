#!/usr/bin/env python3
with open('/home/hamede/.openclaw/workspace/balance-app/chinese_app.py', 'a') as f:
    f.write("""
    def _build_categories_html(self, active_phrases, learned_list):
        \"\"\"Build the category grid HTML\"\"\"
        blocks = []
        for cat_id, category in active_phrases.items():
            name = category["name"]
            icon = category.get("icon", "")
            phrases = category["phrases"]
            cat_learned = sum(1 for p in phrases if p.get("english", "") in learned_list)
            cat_total = len(phrases)
            cat_pct = int((cat_learned / cat_total) * 100) if cat_total > 0 else 0
            
            sq = chr(39)  # single quote
            blocks.append(
                '<div class="category-card" onclick="toggleCategory(' + sq + cat_id + sq + ')">'
                '<div class="category-header">'
                '<div class="category-icon">' + icon + '</div><div>'
                '<div class="category-title">' + name + '</div>'
                '<div class="category-count">' + str(cat_learned) + ' / ' + str(cat_total) + ' (' + str(cat_pct) + '%) learned</div></div></div>'
                '<div class="phrase-list" id="phrases-' + cat_id + '">'
            )
            
            for p in phrases:
                p_id = p.get("english", "")
                is_learned = p_id in learned_list
                cls = " learned" if is_learned else ""
                btn_text = chr(10003) + " Learned" if is_learned else chr(11036) + " Mark Learned"
                bcl = "btn-green" if is_learned else ""
                ch_word = p.get("chinese", p.get("spanish", ""))
                
                blocks.append(
                    '<div class="phrase-card' + cls + '">'
                    '<div class="phrase-english">' + p.get("english","") + '</div>'
                    '<div class="phrase-chinese">' + ch_word + '</div>'
                    '<div class="phrase-pinyin">' + p.get("pinyin","") + '</div>'
                    '<div class="phrase-meaning">' + p.get("meaning","") + '</div>'
                    '<div class="phrase-sounds">"Literal": ' + p.get("sounds_like","") + '</div>'
                    '<div class="phrase-actions">'
                    '<button class="btn reveal-btn" onclick="this.previousElementSibling.previousElementSibling.style.color=' + sq + '#4CAF50' + sq + '">\\U0001f441\\ufe0f</button>'
                    '<button class="btn ' + bcl + '" onclick="toggleLearned(' + sq + p_id + sq + ', this)">' + btn_text + '</button></div></div>'
                )
            
            blocks.append('</div></div>')
        
        return "\\n".join(blocks)
""")
