# 🎤 Kiki – Voice Controlled AI Assistant (Python)

Kiki is a smart, voice-controlled AI assistant built using Python.  
It supports **wake-word detection**, **offline AI responses**, **desktop & web automation**, and **YouTube playback** — all running locally on Windows.

---

## ✨ Key Highlights
- Wake-word based activation (**“Hey Kiki”**)
- Fully voice-controlled (no keyboard needed)
- Offline AI chat using **Ollama (LLaMA)**
- Desktop app control (open / close apps)
- Smart website opening
- Automatic YouTube video playback using Selenium
- Text-to-Speech via Windows SAPI

---

## 🚀 Features

### 🎧 Voice Control
- Wake words: `hey kiki`, `hi kiki`, `hello kiki`
- Continuous listening mode
- Silence detection & auto-sleep

### 🖥️ Desktop Automation
- Open & close apps:
  - Chrome
  - Brave
  - Notepad
  - Calculator
  - CMD
  - VLC
- System-level commands

### 🌐 Web Automation
- Open websites by name (smart domain detection)
- Google search via voice
- Gmail, ChatGPT, Gemini shortcuts

### ▶ YouTube Automation
- Search videos
- Auto-play first result
- Full browser control via Selenium

### 🧠 Offline AI
- Local AI responses using **Ollama**
- No internet required for chat
- Fast & privacy-friendly

---

## 🛠 Tech Stack

| Category | Technology |
|-------|-----------|
| Language | Python |
| Speech Recognition | SpeechRecognition |
| Text-to-Speech | Windows SAPI |
| Browser Automation | Selenium |
| Driver Management | WebDriver Manager |
| Offline AI | Ollama (LLaMA 3.2) |

---

## ⚙️ System Requirements

- **OS:** Windows 10 / 11
- **Python:** 3.10+
- **Browser:** Google Chrome
- **Microphone:** Required
- **Internet:** Required only for YouTube & Google search

---

## 📦 Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/YOUR_USERNAME/kiki-ai-assistant.git
cd kiki-ai-assistant


2️⃣ Create Virtual Environment (Recommended)
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Install Ollama

Download & install Ollama:

https://ollama.com/download


Pull LLaMA model:

ollama pull llama3.2:3b

5️⃣ Run Kiki
python kiki.py

🎙️ Voice Command List
🔔 Wake Kiki
Hey Kiki

🖥 Open Apps
Open chrome
Open notepad
Open calculator
Open vlc

❌ Close Apps
Close chrome
Close notepad
Close vlc

🌐 Web Commands
Open youtube
Open gmail
Open chatgpt
Search python interview questions

▶ YouTube
Play shape of you
Watch ai motivation video

⏰ Time
What is the time

🛑 Control Speech
Stop speaking
Be quiet

💤 Exit Kiki
Stop
Sleep
Exit
Shutdown
Close kiki