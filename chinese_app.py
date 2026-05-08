#!/usr/bin/env python3
"""
Balance App — Growth & Study
Single-file interactive web app: Language Learning + Spiritual Study + Progress Tracking
"""
import http.server
import socketserver
import json
import os
import sys
import webbrowser
import urllib.request
import urllib.error
import re
import socket
import threading
from datetime import datetime


class BalanceApp:
    """Chinese Language Web App - 100 Essential Expressions with Interactive Learning"""

    def __init__(self):
        self.port = 8080
        self.last_updated = datetime.now()
        self.current_language = "chinese"
        self.daily_text = ""
        script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else os.path.dirname(os.path.abspath(sys.argv[0]))
        self.data_dir = os.path.join(script_dir, "data")
        os.makedirs(self.data_dir, exist_ok=True)
        self.progress = self.load_progress()
        self.spanish_data = self._load_spanish_data()
        self.phrases = self._build_chinese_phrases()
        self.study_log = self.load_study_log()
        self.cf_chapters = self._build_cf_chapters()
        self.cf_progress = self.load_cf_progress()
        self._fetch_jw_content()
    def _build_cf_chapters(self):
        """Come Be My Follower book - 18 chapters"""
        return [
            {"num": 1, "title": "\u201cBe My Follower\u201d\u2014What Did Jesus Mean?", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007041",
             "summary": "Jesus' invitation to follow him is for everyone. The wealthy young ruler turned it down because he loved his possessions more. True discipleship requires whole-souled love and self-sacrifice.",
             "key_verses": "Mark 10:21; Luke 9:23"},
            {"num": 2, "title": "\u201cThe Way and the Truth and the Life\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007042",
             "summary": "Jesus is the only way to Jehovah. He is the embodiment of truth and the source of everlasting life. Following him means walking in his footsteps.",
             "key_verses": "John 14:6"},
            {"num": 3, "title": "\u201cI Am . . . Lowly in Heart\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007044",
             "summary": "Jesus' humility was not weakness but strength. He washed his disciples' feet, associated with lowly people, and submitted completely to his Father's will.",
             "key_verses": "Matthew 11:28-30; John 13:3-5"},
            {"num": 4, "title": "\u201cLook! The Lion of the Tribe of Judah\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007045",
             "summary": "Jesus combined lion-like courage with lamb-like gentleness. He fearlessly exposed hypocrisy and faced death, yet showed tender compassion to the downtrodden.",
             "key_verses": "Revelation 5:5"},
            {"num": 5, "title": "\u201cAll the Treasures of Wisdom\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007046",
             "summary": "Jesus possessed divine wisdom\u2014he knew when to speak, when to stay silent, and how to answer trick questions. His wisdom came from his close relationship with Jehovah.",
             "key_verses": "Colossians 2:3; Matthew 22:15-22"},
            {"num": 6, "title": "\u201cHe Learned Obedience\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007047",
             "summary": "Even Jesus, as a perfect Son, learned obedience through suffering. His submission to Jehovah's will, even in Gethsemane and on the cross, sets the ultimate example.",
             "key_verses": "Hebrews 5:8; Luke 22:42"},
            {"num": 7, "title": "\u201cConsider Closely the One Who Has Endured\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007048",
             "summary": "Jesus endured immense suffering\u2014betrayal, mockery, torture, and a painful death. By meditating on his endurance, we gain strength to face our own trials.",
             "key_verses": "Hebrews 12:2-3"},
            {"num": 8, "title": "\u201cFor This I Was Sent\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007050",
             "summary": "Jesus was single-minded in his commission to preach the Kingdom. He never let distractions or opposition sidetrack him from his God-given assignment.",
             "key_verses": "Luke 4:43; Mark 1:38"},
            {"num": 9, "title": "\u201cGo . . . and Make Disciples\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007051",
             "summary": "Jesus trained his disciples to continue his work. He taught by example, gave practical instructions, and assured them of his support. The disciple-making work continues today.",
             "key_verses": "Matthew 28:19-20"},
            {"num": 10, "title": "\u201cIt Is Written\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007052",
             "summary": "Jesus used Scripture to resist temptation and teach truth. He knew the Bible thoroughly, quoted it accurately, and applied it practically in every situation.",
             "key_verses": "Matthew 4:4, 7, 10"},
            {"num": 11, "title": "\u201cNever Has Any Man Spoken Like This\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007053",
             "summary": "Jesus was a master teacher who used simple illustrations, powerful questions, and everyday objects to convey deep spiritual truths. His message was clear, memorable, and heart-touching.",
             "key_verses": "John 7:46; Matthew 7:28-29"},
            {"num": 12, "title": "\u201cWithout an Illustration He Would Not Speak to Them\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007054",
             "summary": "Jesus used parables to teach profound lessons. Stories about lost sheep, seeds, and generous fathers revealed the heart of Jehovah and exposed the motives of listeners.",
             "key_verses": "Matthew 13:34-35"},
            {"num": 13, "title": "\u201cI Love the Father\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007056",
             "summary": "Jesus' entire life was motivated by love for his Father. This love was not sentimental but practical\u2014it moved him to obey, to serve, and to sacrifice.",
             "key_verses": "John 14:31"},
            {"num": 14, "title": "\u201cLarge Crowds Approached Him\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007057",
             "summary": "Jesus was approachable. Despite his heavy workload and constant demands, he welcomed people\u2014children, sinners, the sick, and the outcast. No one was too insignificant for his attention.",
             "key_verses": "Mark 10:13-16"},
            {"num": 15, "title": "\u201cMoved With Pity\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007058",
             "summary": "Jesus' compassion was not just feeling but action. He healed the sick, fed the hungry, and comforted the grieving. His pity moved him to intervene in people's suffering.",
             "key_verses": "Matthew 9:36; 14:14"},
            {"num": 16, "title": "\u201cJesus . . . Loved Them to the End\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007059",
             "summary": "Jesus' love was enduring and unconditional. Even knowing Judas would betray him and Peter would deny him, he loved them. His love did not waver in the face of human weakness.",
             "key_verses": "John 13:1"},
            {"num": 17, "title": "\u201cNo One Has Love Greater Than This\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007060",
             "summary": "Jesus demonstrated the greatest love by laying down his life for his friends. His sacrificial death is the ultimate example of love and the basis for our salvation.",
             "key_verses": "John 15:13"},
            {"num": 18, "title": "\u201cContinue Following Me\u201d", "url": "https://wol.jw.org/en/wol/d/r1/lp-e/1102007061",
             "summary": "The invitation to follow Jesus continues. Despite challenges, persecution, and worldly distractions, those who endure will receive the crown of life. The race is worth running.",
             "key_verses": "John 21:19; Revelation 2:10"}
        ]

    def load_cf_progress(self):
        """Load Come Be My Follower study progress"""
        try:
            path = os.path.join(self.data_dir, "cf_progress.json")
            if os.path.exists(path):
                with open(path, "r") as f:
                    return json.load(f)
        except:
            pass
        return {
            "current_chapter": 1,
            "cycle_day": 0,  # 0=Monday(read), 1-4=Tue-Fri(4Q review)
            "completed_chapters": [],
            "daily_entries": {}
        }

    def save_cf_progress(self):
        """Save Come Be My Follower study progress"""
        try:
            path = os.path.join(self.data_dir, "cf_progress.json")
            with open(path, "w") as f:
                json.dump(self.cf_progress, f)
        except:
            pass

    def _build_chinese_phrases(self):
        return {
        "greetings": {
                "name": "Greetings & Basic Introductions",
                "icon": "👋",
                "phrases": [
                        {
                                "english": "Hello",
                                "chinese": "你好",
                                "pinyin": "Nǐ hǎo",
                                "meaning": "Hello",
                                "sounds_like": "Knee how"
                        },
                        {
                                "english": "Good morning",
                                "chinese": "早上好",
                                "pinyin": "Zǎoshang hǎo",
                                "meaning": "Good morning",
                                "sounds_like": "Zao shang how"
                        },
                        {
                                "english": "Good evening",
                                "chinese": "晚上好",
                                "pinyin": "Wǎnshang hǎo",
                                "meaning": "Good evening",
                                "sounds_like": "Wan shang how"
                        },
                        {
                                "english": "Good night",
                                "chinese": "晚安",
                                "pinyin": "Wǎn'ān",
                                "meaning": "Good night",
                                "sounds_like": "Wan an"
                        },
                        {
                                "english": "How are you?",
                                "chinese": "你好吗？",
                                "pinyin": "Nǐ hǎo ma?",
                                "meaning": "How are you?",
                                "sounds_like": "Knee how ma"
                        },
                        {
                                "english": "I'm fine, thank you",
                                "chinese": "我很好，谢谢",
                                "pinyin": "Wǒ hěn hǎo, xièxiè",
                                "meaning": "I'm fine, thank you",
                                "sounds_like": "Wo hen how, shyeh shyeh"
                        },
                        {
                                "english": "What's your name?",
                                "chinese": "你叫什么名字？",
                                "pinyin": "Nǐ jiào shénme míngzì?",
                                "meaning": "What's your name?",
                                "sounds_like": "Knee jiao shen me ming zi"
                        },
                        {
                                "english": "My name is...",
                                "chinese": "我叫...",
                                "pinyin": "Wǒ jiào...",
                                "meaning": "My name is...",
                                "sounds_like": "Wo jiao"
                        },
                        {
                                "english": "Nice to meet you",
                                "chinese": "很高兴认识你",
                                "pinyin": "Hěn gāoxìng rènshi nǐ",
                                "meaning": "Nice to meet you",
                                "sounds_like": "Hen gao shing ren shi knee"
                        },
                        {
                                "english": "Goodbye",
                                "chinese": "再见",
                                "pinyin": "Zàijiàn",
                                "meaning": "Goodbye",
                                "sounds_like": "Zai jian"
                        },
                        {
                                "english": "See you later",
                                "chinese": "回头见",
                                "pinyin": "Huítóu jiàn",
                                "meaning": "See you later",
                                "sounds_like": "Hway toe jian"
                        },
                        {
                                "english": "See you tomorrow",
                                "chinese": "明天见",
                                "pinyin": "Míngtiān jiàn",
                                "meaning": "See you tomorrow",
                                "sounds_like": "Ming tian jian"
                        },
                        {
                                "english": "Please",
                                "chinese": "请",
                                "pinyin": "Qǐng",
                                "meaning": "Please",
                                "sounds_like": "Ching"
                        },
                        {
                                "english": "Thank you",
                                "chinese": "谢谢",
                                "pinyin": "Xièxiè",
                                "meaning": "Thank you",
                                "sounds_like": "Shyeh shyeh"
                        },
                        {
                                "english": "You're welcome",
                                "chinese": "不客气",
                                "pinyin": "Bù kèqì",
                                "meaning": "You're welcome",
                                "sounds_like": "Boo ker chee"
                        },
                        {
                                "english": "Excuse me",
                                "chinese": "不好意思",
                                "pinyin": "Bù hǎoyìsi",
                                "meaning": "Excuse me",
                                "sounds_like": "Boo how ee suh"
                        },
                        {
                                "english": "Sorry",
                                "chinese": "对不起",
                                "pinyin": "Duìbuqǐ",
                                "meaning": "Sorry",
                                "sounds_like": "Dway boo chee"
                        },
                        {
                                "english": "Yes",
                                "chinese": "是",
                                "pinyin": "Shì",
                                "meaning": "Yes",
                                "sounds_like": "Shir"
                        },
                        {
                                "english": "No",
                                "chinese": "不是",
                                "pinyin": "Bù shì",
                                "meaning": "No",
                                "sounds_like": "Boo shir"
                        },
                        {
                                "english": "Maybe",
                                "chinese": "可能",
                                "pinyin": "Kěnéng",
                                "meaning": "Maybe",
                                "sounds_like": "Ker nung"
                        },
                        {
                                "english": "I understand",
                                "chinese": "我明白",
                                "pinyin": "Wǒ míngbái",
                                "meaning": "I understand",
                                "sounds_like": "Wo ming bai"
                        },
                        {
                                "english": "I don't understand",
                                "chinese": "我不明白",
                                "pinyin": "Wǒ bù míngbái",
                                "meaning": "I don't understand",
                                "sounds_like": "Wo boo ming bai"
                        },
                        {
                                "english": "Can you speak English?",
                                "chinese": "你会说英语吗？",
                                "pinyin": "Nǐ huì shuō Yīngyǔ ma?",
                                "meaning": "Can you speak English?",
                                "sounds_like": "Knee hway shwo Ying yoo ma"
                        },
                        {
                                "english": "I speak a little Chinese",
                                "chinese": "我会说一点中文",
                                "pinyin": "Wǒ huì shuō yīdiǎn Zhōngwén",
                                "meaning": "I speak a little Chinese",
                                "sounds_like": "Wo hway shwo ee dyan Jong wen"
                        }
                ]
        },
        "personal": {
                "name": "Personal Information & Daily Needs",
                "icon": "👤",
                "phrases": [
                        {
                                "english": "How old are you?",
                                "chinese": "你多大了？",
                                "pinyin": "Nǐ duō dà le?",
                                "meaning": "How old are you?",
                                "sounds_like": "Knee dwo da luh"
                        },
                        {
                                "english": "I am [age] years old",
                                "chinese": "我[age]岁了",
                                "pinyin": "Wǒ [age] suì le",
                                "meaning": "I am [age] years old",
                                "sounds_like": "Wo [age] sway luh"
                        },
                        {
                                "english": "Where are you from?",
                                "chinese": "你从哪里来？",
                                "pinyin": "Nǐ cóng nǎlǐ lái?",
                                "meaning": "Where are you from?",
                                "sounds_like": "Knee tsong na lee lie"
                        },
                        {
                                "english": "I'm from...",
                                "chinese": "我来自...",
                                "pinyin": "Wǒ láizì...",
                                "meaning": "I'm from...",
                                "sounds_like": "Wo lie zi"
                        },
                        {
                                "english": "What do you do?",
                                "chinese": "你是做什么的？",
                                "pinyin": "Nǐ shì zuò shénme de?",
                                "meaning": "What do you do?",
                                "sounds_like": "Knee shir dzuo shen me duh"
                        },
                        {
                                "english": "I am a...",
                                "chinese": "我是...",
                                "pinyin": "Wǒ shì...",
                                "meaning": "I am a...",
                                "sounds_like": "Wo shir"
                        },
                        {
                                "english": "Student",
                                "chinese": "学生",
                                "pinyin": "Xuéshēng",
                                "meaning": "Student",
                                "sounds_like": "Shweh shung"
                        },
                        {
                                "english": "Teacher",
                                "chinese": "老师",
                                "pinyin": "Lǎoshī",
                                "meaning": "Teacher",
                                "sounds_like": "Lao shir"
                        },
                        {
                                "english": "Business person",
                                "chinese": "商人",
                                "pinyin": "Shāngrén",
                                "meaning": "Business person",
                                "sounds_like": "Shang ren"
                        },
                        {
                                "english": "Engineer",
                                "chinese": "工程师",
                                "pinyin": "Gōngchéngshī",
                                "meaning": "Engineer",
                                "sounds_like": "Gong cheng shir"
                        },
                        {
                                "english": "Doctor",
                                "chinese": "医生",
                                "pinyin": "Yīshēng",
                                "meaning": "Doctor",
                                "sounds_like": "Ee shung"
                        },
                        {
                                "english": "I'm hungry",
                                "chinese": "我饿了",
                                "pinyin": "Wǒ è le",
                                "meaning": "I'm hungry",
                                "sounds_like": "Wo uh luh"
                        },
                        {
                                "english": "I'm thirsty",
                                "chinese": "我渴了",
                                "pinyin": "Wǒ kě le",
                                "meaning": "I'm thirsty",
                                "sounds_like": "Wo ker luh"
                        },
                        {
                                "english": "I'm tired",
                                "chinese": "我累了",
                                "pinyin": "Wǒ lèi le",
                                "meaning": "I'm tired",
                                "sounds_like": "Wo lay luh"
                        },
                        {
                                "english": "I'm sick",
                                "chinese": "我病了",
                                "pinyin": "Wǒ bìng le",
                                "meaning": "I'm sick",
                                "sounds_like": "Wo bing luh"
                        },
                        {
                                "english": "I need help",
                                "chinese": "我需要帮助",
                                "pinyin": "Wǒ xūyào bāngzhù",
                                "meaning": "I need help",
                                "sounds_like": "Wo shoo yao bang joo"
                        },
                        {
                                "english": "Where is the bathroom?",
                                "chinese": "洗手间在哪里？",
                                "pinyin": "Xǐshǒujiān zài nǎlǐ?",
                                "meaning": "Where is the bathroom?",
                                "sounds_like": "She show jian zai na lee"
                        },
                        {
                                "english": "I'm lost",
                                "chinese": "我迷路了",
                                "pinyin": "Wǒ mílù le",
                                "meaning": "I'm lost",
                                "sounds_like": "Wo mee loo luh"
                        },
                        {
                                "english": "Can you help me?",
                                "chinese": "你能帮我吗？",
                                "pinyin": "Nǐ néng bāng wǒ ma?",
                                "meaning": "Can you help me?",
                                "sounds_like": "Knee nung bang wo ma"
                        },
                        {
                                "english": "I need a doctor",
                                "chinese": "我需要医生",
                                "pinyin": "Wǒ xūyào yīshēng",
                                "meaning": "I need a doctor",
                                "sounds_like": "Wo shoo yao ee shung"
                        },
                        {
                                "english": "It's an emergency",
                                "chinese": "这是紧急情况",
                                "pinyin": "Zhè shì jǐnjí qíngkuàng",
                                "meaning": "It's an emergency",
                                "sounds_like": "Jer shir jin jee ching kwang"
                        },
                        {
                                "english": "Call the police",
                                "chinese": "叫警察",
                                "pinyin": "Jiào jǐngchá",
                                "meaning": "Call the police",
                                "sounds_like": "Jiao jing cha"
                        },
                        {
                                "english": "Call an ambulance",
                                "chinese": "叫救护车",
                                "pinyin": "Jiào jiùhùchē",
                                "meaning": "Call an ambulance",
                                "sounds_like": "Jiao joo hoo cher"
                        },
                        {
                                "english": "Fire!",
                                "chinese": "着火了！",
                                "pinyin": "Zháohuǒ le!",
                                "meaning": "Fire!",
                                "sounds_like": "Jao hwo luh"
                        }
                ]
        },
        "shopping": {
                "name": "Shopping, Location & Relationships",
                "icon": "🛍️",
                "phrases": [
                        {
                                "english": "How much is this?",
                                "chinese": "这个多少钱？",
                                "pinyin": "Zhège duōshǎo qián?",
                                "meaning": "How much is this?",
                                "sounds_like": "Jer guh dwo shao chyan"
                        },
                        {
                                "english": "Too expensive",
                                "chinese": "太贵了",
                                "pinyin": "Tài guì le",
                                "meaning": "Too expensive",
                                "sounds_like": "Tie gway luh"
                        },
                        {
                                "english": "Can you make it cheaper?",
                                "chinese": "可以便宜点吗？",
                                "pinyin": "Kěyǐ piányí diǎn ma?",
                                "meaning": "Can you make it cheaper?",
                                "sounds_like": "Ker ee pyan ee dyan ma"
                        },
                        {
                                "english": "I'll take it",
                                "chinese": "我要这个",
                                "pinyin": "Wǒ yào zhège",
                                "meaning": "I'll take it",
                                "sounds_like": "Wo yao jer guh"
                        },
                        {
                                "english": "I don't want it",
                                "chinese": "我不要",
                                "pinyin": "Wǒ bù yào",
                                "meaning": "I don't want it",
                                "sounds_like": "Wo boo yao"
                        },
                        {
                                "english": "Do you have...?",
                                "chinese": "你有...吗？",
                                "pinyin": "Nǐ yǒu... ma?",
                                "meaning": "Do you have...?",
                                "sounds_like": "Knee yo... ma"
                        },
                        {
                                "english": "Where can I buy...?",
                                "chinese": "我在哪里可以买...？",
                                "pinyin": "Wǒ zài nǎlǐ kěyǐ mǎi...?",
                                "meaning": "Where can I buy...?",
                                "sounds_like": "Wo zai na lee ker ee my"
                        },
                        {
                                "english": "I'm looking for...",
                                "chinese": "我在找...",
                                "pinyin": "Wǒ zài zhǎo...",
                                "meaning": "I'm looking for...",
                                "sounds_like": "Wo zai jao"
                        },
                        {
                                "english": "What time does it open?",
                                "chinese": "几点开门？",
                                "pinyin": "Jǐ diǎn kāimén?",
                                "meaning": "What time does it open?",
                                "sounds_like": "Jee dyan kai men"
                        },
                        {
                                "english": "What time does it close?",
                                "chinese": "几点关门？",
                                "pinyin": "Jǐ diǎn guānmén?",
                                "meaning": "What time does it close?",
                                "sounds_like": "Jee dyan gwan men"
                        },
                        {
                                "english": "Is there a discount?",
                                "chinese": "有折扣吗？",
                                "pinyin": "Yǒu zhékòu ma?",
                                "meaning": "Is there a discount?",
                                "sounds_like": "Yo jer ko ma"
                        },
                        {
                                "english": "Can I try it on?",
                                "chinese": "我可以试穿吗？",
                                "pinyin": "Wǒ kěyǐ shìchuān ma?",
                                "meaning": "Can I try it on?",
                                "sounds_like": "Wo ker ee shir chwan ma"
                        },
                        {
                                "english": "Where is...?",
                                "chinese": "...在哪里？",
                                "pinyin": "... zài nǎlǐ?",
                                "meaning": "Where is...?",
                                "sounds_like": "... zai na lee"
                        },
                        {
                                "english": "How do I get to...?",
                                "chinese": "我怎么去...？",
                                "pinyin": "Wǒ zěnme qù...?",
                                "meaning": "How do I get to...?",
                                "sounds_like": "Wo zen me choo"
                        },
                        {
                                "english": "Is it far?",
                                "chinese": "远吗？",
                                "pinyin": "Yuǎn ma?",
                                "meaning": "Is it far?",
                                "sounds_like": "Ywan ma"
                        },
                        {
                                "english": "Is it near?",
                                "chinese": "近吗？",
                                "pinyin": "Jìn ma?",
                                "meaning": "Is it near?",
                                "sounds_like": "Jin ma"
                        },
                        {
                                "english": "Go straight",
                                "chinese": "直走",
                                "pinyin": "Zhí zǒu",
                                "meaning": "Go straight",
                                "sounds_like": "Jer dzoe"
                        },
                        {
                                "english": "Turn left",
                                "chinese": "左转",
                                "pinyin": "Zuǒ zhuǎn",
                                "meaning": "Turn left",
                                "sounds_like": "Dzwo jwan"
                        },
                        {
                                "english": "Turn right",
                                "chinese": "右转",
                                "pinyin": "Yòu zhuǎn",
                                "meaning": "Turn right",
                                "sounds_like": "Yo jwan"
                        },
                        {
                                "english": "This is my friend",
                                "chinese": "这是我的朋友",
                                "pinyin": "Zhè shì wǒ de péngyǒu",
                                "meaning": "This is my friend",
                                "sounds_like": "Jer shir wo duh pung yo"
                        },
                        {
                                "english": "This is my family",
                                "chinese": "这是我的家人",
                                "pinyin": "Zhè shì wǒ de jiārén",
                                "meaning": "This is my family",
                                "sounds_like": "Jer shir wo duh jya ren"
                        },
                        {
                                "english": "I'm married",
                                "chinese": "我结婚了",
                                "pinyin": "Wǒ jiéhūn le",
                                "meaning": "I'm married",
                                "sounds_like": "Wo jyeh hwun luh"
                        },
                        {
                                "english": "I'm single",
                                "chinese": "我单身",
                                "pinyin": "Wǒ dānshēn",
                                "meaning": "I'm single",
                                "sounds_like": "Wo dan shen"
                        },
                        {
                                "english": "Do you have children?",
                                "chinese": "你有孩子吗？",
                                "pinyin": "Nǐ yǒu háizi ma?",
                                "meaning": "Do you have children?",
                                "sounds_like": "Knee yo hi dzuh ma"
                        },
                        {
                                "english": "I have [number] children",
                                "chinese": "我有[number]个孩子",
                                "pinyin": "Wǒ yǒu [number] gè háizi",
                                "meaning": "I have [number] children",
                                "sounds_like": "Wo yo [number] guh hi dzuh"
                        }
                ]
        },
        "daily": {
                "name": "Daily Activities, Plans & Time",
                "icon": "⏰",
                "phrases": [
                        {
                                "english": "What time is it?",
                                "chinese": "现在几点了？",
                                "pinyin": "Xiànzài jǐ diǎn le?",
                                "meaning": "What time is it?",
                                "sounds_like": "Shyan zai jee dyan luh"
                        },
                        {
                                "english": "It's [time] o'clock",
                                "chinese": "[time]点了",
                                "pinyin": "[time] diǎn le",
                                "meaning": "It's [time] o'clock",
                                "sounds_like": "[time] dyan luh"
                        },
                        {
                                "english": "Morning",
                                "chinese": "早上",
                                "pinyin": "Zǎoshang",
                                "meaning": "Morning",
                                "sounds_like": "Zao shang"
                        },
                        {
                                "english": "Afternoon",
                                "chinese": "下午",
                                "pinyin": "Xiàwǔ",
                                "meaning": "Afternoon",
                                "sounds_like": "Shya woo"
                        },
                        {
                                "english": "Evening",
                                "chinese": "晚上",
                                "pinyin": "Wǎnshang",
                                "meaning": "Evening",
                                "sounds_like": "Wan shang"
                        },
                        {
                                "english": "Night",
                                "chinese": "晚上",
                                "pinyin": "Wǎnshang",
                                "meaning": "Night",
                                "sounds_like": "Wan shang"
                        },
                        {
                                "english": "Today",
                                "chinese": "今天",
                                "pinyin": "Jīntiān",
                                "meaning": "Today",
                                "sounds_like": "Jin tian"
                        },
                        {
                                "english": "Tomorrow",
                                "chinese": "明天",
                                "pinyin": "Míngtiān",
                                "meaning": "Tomorrow",
                                "sounds_like": "Ming tian"
                        },
                        {
                                "english": "Yesterday",
                                "chinese": "昨天",
                                "pinyin": "Zuótiān",
                                "meaning": "Yesterday",
                                "sounds_like": "Dzwo tian"
                        },
                        {
                                "english": "What day is today?",
                                "chinese": "今天星期几？",
                                "pinyin": "Jīntiān xīngqī jǐ?",
                                "meaning": "What day is today?",
                                "sounds_like": "Jin tian shing chee jee"
                        },
                        {
                                "english": "Monday",
                                "chinese": "星期一",
                                "pinyin": "Xīngqī yī",
                                "meaning": "Monday",
                                "sounds_like": "Shing chee ee"
                        },
                        {
                                "english": "Tuesday",
                                "chinese": "星期二",
                                "pinyin": "Xīngqī èr",
                                "meaning": "Tuesday",
                                "sounds_like": "Shing chee er"
                        },
                        {
                                "english": "Wednesday",
                                "chinese": "星期三",
                                "pinyin": "Xīngqī sān",
                                "meaning": "Wednesday",
                                "sounds_like": "Shing chee san"
                        },
                        {
                                "english": "Thursday",
                                "chinese": "星期四",
                                "pinyin": "Xīngqī sì",
                                "meaning": "Thursday",
                                "sounds_like": "Shing chee suh"
                        },
                        {
                                "english": "Friday",
                                "chinese": "星期五",
                                "pinyin": "Xīngqī wǔ",
                                "meaning": "Friday",
                                "sounds_like": "Shing chee woo"
                        },
                        {
                                "english": "Saturday",
                                "chinese": "星期六",
                                "pinyin": "Xīngqī liù",
                                "meaning": "Saturday",
                                "sounds_like": "Shing chee lee oh"
                        },
                        {
                                "english": "Sunday",
                                "chinese": "星期日",
                                "pinyin": "Xīngqī rì",
                                "meaning": "Sunday",
                                "sounds_like": "Shing chee rir"
                        },
                        {
                                "english": "What are you doing?",
                                "chinese": "你在做什么？",
                                "pinyin": "Nǐ zài zuò shénme?",
                                "meaning": "What are you doing?",
                                "sounds_like": "Knee zai dzuo shen me"
                        },
                        {
                                "english": "I'm working",
                                "chinese": "我在工作",
                                "pinyin": "Wǒ zài gōngzuò",
                                "meaning": "I'm working",
                                "sounds_like": "Wo zai gong dzuo"
                        },
                        {
                                "english": "I'm studying",
                                "chinese": "我在学习",
                                "pinyin": "Wǒ zài xuéxí",
                                "meaning": "I'm studying",
                                "sounds_like": "Wo zai shweh shee"
                        },
                        {
                                "english": "I'm eating",
                                "chinese": "我在吃饭",
                                "pinyin": "Wǒ zài chīfàn",
                                "meaning": "I'm eating",
                                "sounds_like": "Wo zai chir fan"
                        },
                        {
                                "english": "I'm going to...",
                                "chinese": "我要去...",
                                "pinyin": "Wǒ yào qù...",
                                "meaning": "I'm going to...",
                                "sounds_like": "Wo yao choo"
                        },
                        {
                                "english": "I want to...",
                                "chinese": "我想...",
                                "pinyin": "Wǒ xiǎng...",
                                "meaning": "I want to...",
                                "sounds_like": "Wo shyang"
                        },
                        {
                                "english": "I need to...",
                                "chinese": "我需要...",
                                "pinyin": "Wǒ xūyào...",
                                "meaning": "I need to...",
                                "sounds_like": "Wo shoo yao"
                        },
                        {
                                "english": "Let's go",
                                "chinese": "我们走吧",
                                "pinyin": "Wǒmen zǒu ba",
                                "meaning": "Let's go",
                                "sounds_like": "Wo men dzoe ba"
                        }
                ]
        }
}
    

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
            lang_flag = "\U0001f1ea\U0001f1f8"
            lang_display = "Spanish"
        else:
            lang_flag = "\U0001f1e8\U0001f1f3"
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
            icon = "\u2705" if completed else "\u2B1C"
            rc = 'class="study-done"' if completed else ""
            study_rows += (
                '<tr {} onclick="openStudyEntry(\'"{}\'")">'
                '<td class="day-col">{} {}</td>'
                '<td class="passage-col">{}</td>'
                '<td class="insight-col">{}</td>'
                '<td class="apply-col">{}</td></tr>'
            ).format(rc, day, icon, day,
                     passage if passage else "\u2014",
                     insight if insight else "\u2014",
                     application if application else "\u2014")
        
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
        html = html.replace("DAILY_TEXT", self.daily_text or "Isaiah 58-59 \u2014 This week's Bible reading")
        html = html.replace("CATEGORIES_HTML", categories_html)
        html = html.replace("WEEK_START", study.get("week_start", "2026-05-04"))
        html = html.replace("WEEK_END", study.get("week_end", "2026-05-10"))
        html = html.replace("COMPLETED_DAYS", str(completed_days))
        html = html.replace("COMPLETED_PCT", str(completed_pct))
        html = html.replace("STUDY_ROWS", study_rows)
        
        # CF Book integration
        cf = self.cf_progress
        chapters = self.cf_chapters
        curr = cf.get("current_chapter", 1)
        cyc = cf.get("cycle_day", 0)
        ch = chapters[curr - 1]
        cycle_labels = ["Read", "4Q Review Day 1", "4Q Review Day 2", "4Q Review Day 3", "4Q Review Day 4"]
        
        html = html.replace("CF_CURRENT_CHAPTER", str(curr))
        html = html.replace("CF_TOTAL_CHAPTERS", str(len(chapters)))
        html = html.replace("CF_CHAPTER_TITLE", ch["title"])
        html = html.replace("CF_CHAPTER_SUMMARY", ch["summary"])
        html = html.replace("CF_KEY_VERSES", ch["key_verses"])
        html = html.replace("CF_CYCLE_LABEL", cycle_labels[cyc])
        html = html.replace("CF_CHAPTER_URL", ch["url"])
        html = html.replace("CF_COMPLETED", str(len(cf.get("completed_chapters", []))))
        
        # Build CF daily table rows
        cf_week_days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
        cf_rows = ""
        for d in cf_week_days:
            entry = cf.get("daily_entries", {}).get(d, {})
            done = entry.get("completed", False)
            icon = "\u2705" if done else "\u2B1C"
            rc = 'class="study-done"' if done else ""
            note = entry.get("note", "")
            cf_rows += (
                '<tr {} onclick="openCfEntry(\'{}\')">'
                '<td class="day-col">{} {}</td>'
                '<td class="passage-col">{}</td>'
                '<td class="insight-col">{}</td></tr>'
            ).format(rc, d, icon, d,
                     note[:60] + "..." if len(note) > 60 else (note if note else "\u2014"),
                     entry.get("focus", "\u2014"))
        html = html.replace("CF_STUDY_ROWS", cf_rows)
        
        return html
    def _build_categories_html(self, active_phrases, learned_list):
        """Build the category grid HTML"""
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
                    '<button class="btn reveal-btn" onclick="this.previousElementSibling.previousElementSibling.style.color=' + sq + '#4CAF50' + sq + '">\U0001f441\ufe0f</button>'
                    '<button class="btn ' + bcl + '" onclick="toggleLearned(' + sq + p_id + sq + ', this)">' + btn_text + '</button></div></div>'
                )
            
            blocks.append('</div></div>')
        
        return "\n".join(blocks)


    def generate_study_guide(self):
        """Generate standalone study guide HTML page"""
        study = self.study_log
        week_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        completed_days = sum(1 for d in week_days if study.get("daily", {}).get(d, {}).get("completed", False))
        
        rows = ""
        for day in week_days:
            entry = study.get("daily", {}).get(day, {})
            icon = "\u2705" if entry.get("completed") else "\u2B1C"
            rc = 'class="study-done"' if entry.get("completed") else ""
            rows += "<tr {}><td>{} {}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
                rc, icon, day, entry.get("passage", "\u2014"),
                entry.get("insight", "\u2014"), entry.get("application", "\u2014"))
        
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
    <h1>\U0001f54a\ufe0f Weekly Bible Study</h1>
    <p style="color:#888;">{} to {} \u2022 Isaiah 58-59</p>
    <p>\U0001f4cb {} of 7 days completed</p>
    <div class="card">
        <h3>This Week\'s Passage: Isaiah 58-59</h3>
        <p><strong>Theme:</strong> True Worship, Fasting, and Jehovah\'s Salvation</p>
        <p><strong>Key Verse:</strong> Isaiah 58:6-7</p>
        <h3>\u2753 Study Questions</h3>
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
    <div class="footer"><p>Growth and Balance \u2022 Balance App</p></div>
</div>
</body></html>""".format(
            study.get("week_start", "2026-05-04"),
            study.get("week_end", "2026-05-10"),
            completed_days, rows)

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
                        self._json({"success": True, "learned": is_learned,
                                    "count": len(learned), "total": total, "progress": pct})
                    else:
                        self._json({"success": False})
                elif self.path == "/study":
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Cache-Control", "no-cache")
                    self.end_headers()
                    self.wfile.write(AppHandler.app.generate_study_guide().encode("utf-8"))
                elif self.path == "/progress":
                    self._json({"progress": AppHandler.app.progress})
                elif self.path == "/study-log":
                    self._json({"success": True, "log": AppHandler.app.study_log})
                elif self.path == "/cf-progress":
                    self._json({"success": True, "progress": AppHandler.app.cf_progress})
                elif self.path.startswith("/cf-chapter"):
                    from urllib.parse import parse_qs, urlparse
                    qs = parse_qs(urlparse(self.path).query)
                    n = int(qs.get("n", [1])[0])
                    chapters = AppHandler.app.cf_chapters
                    if 1 <= n <= len(chapters):
                        self._json({"success": True, "chapter": chapters[n-1], "total": len(chapters)})
                    else:
                        self._json({"success": False, "error": "Invalid chapter number"})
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
                elif self.path.startswith("/cf-entry"):
                    length = int(self.headers.get("Content-Length", 0))
                    if length > 0:
                        body = self.rfile.read(length).decode("utf-8")
                        data = json.loads(body)
                        app = AppHandler.app
                        day = data.get("day")
                        if day:
                            app.cf_progress.setdefault("daily_entries", {})[day] = {
                                "note": data.get("note", ""),
                                "focus": data.get("focus", ""),
                                "completed": data.get("completed", False)
                            }
                            app.save_cf_progress()
                            self._json({"success": True})
                        else:
                            self._json({"success": False, "error": "Missing day"})
                    else:
                        self._json({"success": False})
                elif self.path.startswith("/cf-advance"):
                    """Advance to next chapter on Monday"""
                    app = AppHandler.app
                    curr = app.cf_progress.get("current_chapter", 1)
                    completed = app.cf_progress.get("completed_chapters", [])
                    if curr not in completed:
                        completed.append(curr)
                    app.cf_progress["completed_chapters"] = completed
                    app.cf_progress["current_chapter"] = curr + 1
                    app.cf_progress["cycle_day"] = 0
                    app.cf_progress["daily_entries"] = {}
                    app.save_cf_progress()
                    self._json({"success": True, "new_chapter": curr + 1})
                elif self.path.startswith("/cf-set-cycle"):
                    """Set the cycle day (0=read, 1-4=review)"""
                    length = int(self.headers.get("Content-Length", 0))
                    if length > 0:
                        body = self.rfile.read(length).decode("utf-8")
                        data = json.loads(body)
                        app = AppHandler.app
                        app.cf_progress["cycle_day"] = int(data.get("cycle_day", 0))
                        app.save_cf_progress()
                        self._json({"success": True})
                else:
                    self._json({"success": False, "error": "Unknown endpoint"})
            
            def _json(self, data):
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps(data).encode("utf-8"))
            
            def log_message(self, format, *args):
                pass
        
        AppHandler.app = self
        server = ReuseTCPServer(("0.0.0.0", self.port), AppHandler)
        print("\U0001f310 Balance App started: http://localhost:{}".format(self.port))
        print("\U0001f4cb Open in browser or press Ctrl+C to stop")
        print("")
        print("\U0001f99c BALANCE SKILL ACTIVE:")
        print("  \u2022 \U0001f1e8\U0001f1f3 Chinese: 98 phrases")
        print("  \u2022 \U0001f1ea\U0001f1f8 Spanish: 50 phrases")
        print("  \u2022 Switch between languages anytime")
        print("  \u2022 Separate progress tracking per language")
        ch = self.cf_chapters[self.cf_progress.get("current_chapter", 1) - 1]
        print("  \u2022 \U0001f54a\ufe0f Come Be My Follower: Ch." + str(ch["num"]) + " \u2014 " + ch["title"])
        print("  \u2022 Mon=Read | Tue-Fri=4Q Meditation | 18 chapters total")
        print("  \u2022 Daily study log with 4-question method")
        print("  \u2022 Interactive learning with search & reveal")
        print("  \u2022 Daily streak tracking")
        print("")
        print("\U0001f4da LEARNING FEATURES:")
        print("  \u2022 English \u2192 Chinese (Pinyin) \u2192 Meaning")
        print("  \u2022 'Sounds Like' pronunciation guide")
        print("  \u2022 Mark phrases as learned")
        print("  \u2022 Track daily streak")
        print("  \u2022 Mobile responsive design")
        print("  \u2022 Black/Red/White palette")
        print("  \u2022 Minimalist, clean interface")
        print("  \u2022 Category-based organization")
        print("  \u2022 Visual progress indicators")
        print("")
        print("============================================================")
        print("Balance App - Growth & Study")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            server.server_close()


if __name__ == "__main__":
    app = BalanceApp()
    app.start_server()
