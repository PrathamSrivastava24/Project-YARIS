<div align="center">

# Project YARIS

**Your AI Responsive Intelligent System — Voice & Web Personal Assistant**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google-Gemini%20AI-4285F4?logo=google&logoColor=white)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A modular Python personal assistant featuring both a **cloud-ready Streamlit Web Edition (`app.py`)** and a **Windows Desktop Voice Assistant (`jarvis.py`)** with speech recognition, text-to-speech, Gemini AI chat, live weather, news headlines, translation, Wikipedia search, desktop automation, and interactive mini-games.

</div>

---

## Features

### Web Edition (`app.py`)
- **AI Command Console:** Natural-language command routing (time, date, weather, Wikipedia) + optional **Google Gemini** conversational AI (`GEMINI_API_KEY`) and **gTTS** browser voice playback.
- **Live Weather & News:** Real-time city weather via OpenWeatherMap (with zero-config **Open-Meteo** fallback) and category news headlines via NewsAPI (with **Google News RSS** fallback).
- **Translator & Wikipedia:** Multi-language translation (`googletrans`) and instant Wikipedia summaries with article links.
- **Interactive Mini-Games:** Built-in **Tic-Tac-Toe** and **Rock Paper Scissors** directly in the browser.

### Desktop Voice Mode (`jarvis.py`)
- **Hands-Free Voice Control:** Continuous voice command recognition (`SpeechRecognition` + Google Speech API) and Windows SAPI5 speech synthesis (`pyttsx3`).
- **System & Media Automation:** Launch/close apps (`Dictapp.py`), control YouTube playback & system volume (`keyboard.py`), capture screenshots, set alarms (`alarm.py`), and save spoken reminders.
- **WhatsApp Messaging:** Voice-guided WhatsApp messaging via `pywhatkit` (`whatsapp.py`).
- **Password Protection:** Startup authentication via `YARIS_PASSWORD` or local `password.txt`.

---

## Project Structure

```text
├── app.py                     # Streamlit Web Edition (deployable to Streamlit Cloud / HF Spaces)
├── jarvis.py                  # Main Windows Desktop Voice Assistant entrypoint
├── Dictapp.py                 # Application & browser tab launcher/closer
├── GreetMe.py                 # Time-aware voice greeting helper
├── NewsRead.py                # NewsAPI category headline reader
├── SearchNow.py               # Google, YouTube & Wikipedia voice search
├── Tictac.py                  # Console Tic-Tac-Toe mini-game
├── translator.py              # Voice-guided language translator
├── whatsapp.py                # Automated WhatsApp message sender
├── alarm.py                   # Background alarm ring handler
├── keyboard.py                # Media volume control via pynput
├── musicLibrary.py            # Curated YouTube playlist shortcuts
├── requirements.txt           # Cloud-safe web app dependencies
├── requirements-desktop.txt   # Full desktop voice & automation dependencies
├── .env.example               # Environment variable template
└── .streamlit/config.toml     # Streamlit dark theme settings
```

---

## Quick Start

### Option 1: Run the Web Edition (Cross-Platform)

```bash
git clone <your-repo-url>
cd PROJECT-YARIS
pip install -r requirements.txt
streamlit run app.py
```

### Option 2: Run the Windows Voice Assistant

```bash
pip install -r requirements-desktop.txt
cp .env.example .env   # Fill in any optional API keys
python jarvis.py
```

---

## Configuration (`.env`)

All API keys and personal settings are loaded from environment variables (never hardcoded):

| Variable | Purpose | Required? |
|----------|---------|-----------|
| `GEMINI_API_KEY` | Enables conversational AI in the console & `test.py` | Optional |
| `OPENWEATHER_API_KEY` | Weather lookup in `jarvis.py` & `app.py` (falls back to Open-Meteo in web UI) | Optional |
| `NEWS_API_KEY` | News headlines in `NewsRead.py` & `app.py` (falls back to Google News RSS in web UI) | Optional |
| `YARIS_PASSWORD` | Startup password for `jarvis.py` | Optional |
| `WHATSAPP_CONTACT_1` / `2` | Phone numbers in E.164 format for `whatsapp.py` | Optional |

---

## Cloud Deployment (Streamlit Community Cloud)

1. Push this repository to GitHub.
2. Open [share.streamlit.io](https://share.streamlit.io/), select your repository, and set the main file path to `app.py`.
3. Optionally add `GEMINI_API_KEY`, `OPENWEATHER_API_KEY`, or `NEWS_API_KEY` under **App Settings → Secrets**.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
