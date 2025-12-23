# ================== IMPORTS ==================
import speech_recognition as sr
import win32com.client
import os
import time
import subprocess
import ollama
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# ================== CONFIG ==================
WAKE_WORDS = ["hey kiki", "hay kiki","hi kiki", "hello kiki"]

APP_PATHS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "cmd": "cmd.exe",
    "command prompt": "cmd.exe",
    "explorer": "explorer.exe",
    "settings": "ms-settings:",
    "control panel": "control.exe",
    "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe"
}

PROCESS_NAMES = {
    "chrome": "chrome.exe",
    "brave": "brave.exe",
    "notepad": "notepad.exe",
    "calculator": "calculator.exe",
    "cmd": "cmd.exe",
    "explorer": "explorer.exe",
    "vlc": "vlc.exe"
}
WEB_APPS = {
    "youtube": "https://www.youtube.com",
    "chatgpt": "https://chat.openai.com",
    "gemini": "https://gemini.google.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com"
}
DOMAIN_SUFFIXES = [
    ".com",
    ".in",
    ".ai",
    ".org",
    ".net",
    ".co",
    ".io"
]


MODEL_NAME = "llama3.2:3b"
USER_HOME = os.path.expanduser("~")
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


# ================== VOICE ==================
speaker = win32com.client.Dispatch("SAPI.SpVoice")
speaker.Rate = 1
speaker.Volume = 100

is_speaking = False
listen_counter = 0


# ================== STOP SPEAKING ==================
def stop_speaking():
    global is_speaking
    is_speaking = False
    try:
        speaker.Speak("", 3)
    except:
        pass


# ================== SPEAK ==================
def assistant_speaks(text):
    global is_speaking

    stop_speaking()
    is_speaking = True
    print("Kiki:", text)

    MAX_CHARS = 200
    chunks = []

    while len(text) > MAX_CHARS:
        split_at = text[:MAX_CHARS].rfind(".")
        if split_at == -1:
            split_at = MAX_CHARS
        chunks.append(text[:split_at + 1])
        text = text[split_at + 1:]

    chunks.append(text)

    for chunk in chunks:
        if chunk.strip():
            speaker.Speak(chunk, 1)  # async
            time.sleep(0.15)

    is_speaking = False



# ================== MIC SETUP ==================
r = sr.Recognizer()
r.energy_threshold = 400
r.dynamic_energy_threshold = True
r.dynamic_energy_adjustment_damping = 0.15
r.dynamic_energy_ratio = 1.6
r.pause_threshold = 1.5
r.phrase_threshold = 0.2
r.non_speaking_duration = 0.8

mic = sr.Microphone(sample_rate=16000)

with mic as source:
    print("🔧 Calibrating microphone (stay silent)......")
    r.adjust_for_ambient_noise(source, duration=3)
    print("✅ Energy threshold:", r.energy_threshold)


# ================== LISTEN ==================
def listen_fast(limit=8):
    global listen_counter

    if is_speaking:
        time.sleep(0.3)
        return ""
    
    try:
        listen_counter += 1

        # 🔄 Reset recognizer every 6 listens
        if listen_counter >= 6:
            r.energy_threshold = 400
            listen_counter = 0
            print("🔄 Mic reset")

        with mic as source:
            audio = r.listen(source, timeout=3, phrase_time_limit=limit)

        if len(audio.frame_data) < 5000:
            return ""
        
        text = r.recognize_google(audio, language="en-IN").lower()
        print("You:", text)
        stop_speaking()
        return text

    except sr.WaitTimeoutError:
        print("🔇 Silence detected")
        return ""

    except sr.UnknownValueError:
        print("❌ Could not understand")
        return ""

    except Exception as e:
        print("Mic error:", e)
        return ""


# ================== BROWSER ==================
def open_in_chrome(url):
    subprocess.Popen([CHROME_PATH, url], shell=False)


# ================== OFFLINE AI ==================
def offline_ai_reply(prompt):
    try:
        res = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are Kiki, concise and helpful."},
                {"role": "user", "content": prompt}
            ]
        )
        return res["message"]["content"]
    except:
        return "Offline AI is not responding."


# ================== YOUTUBE ==================
def play_youtube_video(query):
    assistant_speaks(f"Playing {query} on YouTube")

    options = webdriver.ChromeOptions()
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get("https://www.youtube.com")
    time.sleep(2)

    search = driver.find_element(By.NAME, "search_query")
    search.send_keys(query)
    search.send_keys(Keys.RETURN)

    time.sleep(3)
    driver.find_element(By.XPATH, '(//a[@id="video-title"])[1]').click()
#===============================OPEN WEBSITE==========================
def open_website_smart(name):
    name = name.replace(" ", "").lower()

    for suffix in DOMAIN_SUFFIXES:
        url = f"https://www.{name}{suffix}"
        try:
            assistant_speaks(f"Opening {name}{suffix}")
            open_in_chrome(url)
            return True
        except:
            continue

    return False

# ================== OPEN APP ==================
def open_app(app_name):
    app_name = app_name.lower().strip()

    # 🌐 Web apps (YouTube, ChatGPT, Gemini, etc.)
    if app_name in WEB_APPS:
        assistant_speaks(f"Opening {app_name}")
        open_in_chrome(WEB_APPS[app_name])
        return

    # 🖥️ Desktop apps
    if app_name in APP_PATHS:
        assistant_speaks(f"Opening {app_name}")
        os.startfile(APP_PATHS[app_name])
        return
    # 🌍 Smart website detection (.com, .in, .ai, .org, etc.)
    if open_website_smart(app_name):
        return

    # 🔍 Fallback → Google search
    # 🌐 Try opening as website directly
    assistant_speaks(f"Opening {app_name}")
    open_in_chrome(f"https://www.{app_name}.com")




# ================== CLOSE APP ==================
def close_app(app_name):
    app_name = app_name.lower()
    if app_name in PROCESS_NAMES:
        assistant_speaks(f"Closing {app_name}")
        os.system(f"taskkill /f /im {PROCESS_NAMES[app_name]}")
    else:
        assistant_speaks(f"I don't know how to close {app_name}")


# ================== HANDLE INPUT ==================
def handle_input(text):
    # OPEN APP
    if text.startswith("open"):
        open_app(text.replace("open", "").strip())
        return True
    # CLOSE APP
    if text.startswith("close"):
        close_app(text.replace("close", "").strip())
        return True
    # STOP READING(NO EXIT)
    if any(x in text for x in ["stop reading", "stop speaking", "be quiet", "enough"]):
        stop_speaking()
        print("🛑 Reading stopped")
        return True
    # EXIT  COMPLETELY
    if any(x in text for x in ["stop", "sleep", "exit", "bye", "shutdown", "close kiki"]):
        time.sleep(0.2)
        assistant_speaks("KIKI stopped completely")
        print("🛑 KIKI stopped completely")
        stop_speaking()
        os._exit(0)
    # SEARCH/FIND
    if text.startswith("search") or text.startswith("find"):
        query = text.replace("search", "").replace("find", "").strip()
        if query:
            assistant_speaks(f"Searching {query}")
            open_in_chrome("https://www.google.com/search?q=" + query.replace(" ", "+"))
        return True
    # PLAY/WATCH
    if text.startswith("play") or text.startswith("watch"):
        query = text.replace("play", "").replace("watch", "").replace("youtube", "").strip()
        if query:
            play_youtube_video(query)
        else:
            open_in_chrome("https://www.youtube.com")
        return True
    # TIME
    if "time" in text:
        assistant_speaks(datetime.now().strftime("Time is %I:%M %p"))
        return True
    # AI CHAT
    assistant_speaks(offline_ai_reply(text))
    return True

def listen_for_wake():
    try:
        with mic as source:
            audio = r.listen(source, timeout=None, phrase_time_limit=3)

        text = r.recognize_google(audio, language="en-IN").lower()
        print("Wake heard:", text)
        return any(wake in text for wake in WAKE_WORDS)

    except:
        return False


# ================== MAIN ==================
if __name__ == "__main__":
    assistant_speaks("Kiki is running")

    while True:
        print("🟣 Waiting for wake word...")
        
        if listen_for_wake():
            assistant_speaks("I am listening")

            silence = 0
            while silence < 4:
                command = listen_fast(7)

                if not command:
                    silence += 1
                    continue

                silence = 0
                handle_input(command)

                with mic as source:
                    r.adjust_for_ambient_noise(source, duration=0.5)

            assistant_speaks("Going back to sleep")