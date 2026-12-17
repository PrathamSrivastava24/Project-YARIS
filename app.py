"""YARIS — AI Personal Assistant (Streamlit Web Edition)."""

import asyncio
import datetime
import inspect
import io
import json
import os
import random
import xml.etree.ElementTree as ET

import requests
import streamlit as st
import streamlit.components.v1 as components
import wikipedia
from gtts import gTTS

try:
    import speech_recognition as sr
    SR_OK = True
except Exception:
    SR_OK = False

try:
    import google.generativeai as genai
    GENAI_OK = True
except Exception:
    GENAI_OK = False

try:
    from googletrans import LANGUAGES, Translator
    TRANS_OK = True
except Exception:
    LANGUAGES = {"en": "english", "hi": "hindi", "es": "spanish", "fr": "french", "de": "german"}
    TRANS_OK = False


st.set_page_config(page_title="YARIS AI Assistant", page_icon="🤖", layout="wide")


def get_secret(name: str, default: str = "") -> str:
    """Read configuration from environment variables or Streamlit secrets."""
    val = os.getenv(name, "")
    if val:
        return val
    try:
        return str(st.secrets.get(name, default))
    except Exception:
        return default


def transcribe_audio_bytes(wav_bytes: bytes) -> str:
    """Transcribe browser-recorded WAV audio using SpeechRecognition."""
    if not SR_OK:
        return ""
    recognizer = sr.Recognizer()
    with sr.AudioFile(io.BytesIO(wav_bytes)) as source:
        audio = recognizer.record(source)
    return recognizer.recognize_google(audio)


def text_to_speech_bytes(text: str, lang: str = "en") -> bytes | None:
    """Synthesize spoken audio bytes using gTTS."""
    try:
        buf = io.BytesIO()
        gTTS(text=text[:500], lang=lang).write_to_fp(buf)
        buf.seek(0)
        return buf.read()
    except Exception:
        return None


def fetch_weather(city: str, api_key: str = "") -> tuple[bool, dict | str]:
    """Fetch live weather via OpenWeatherMap (if key given) or Open-Meteo (free fallback)."""
    city = city.strip() or "Greater Noida"
    if api_key:
        try:
            url = "https://api.openweathermap.org/data/2.5/weather"
            resp = requests.get(url, params={"q": city, "appid": api_key, "units": "metric"}, timeout=10)
            data = resp.json()
            if resp.status_code == 200 and data.get("cod") == 200:
                return True, {
                    "city": f"{data['name']}, {data.get('sys', {}).get('country', '')}".strip(", "),
                    "temp": data["main"]["temp"],
                    "feels_like": data["main"]["feels_like"],
                    "humidity": data["main"]["humidity"],
                    "wind": data["wind"]["speed"],
                    "desc": data["weather"][0]["description"].title(),
                    "source": "OpenWeatherMap",
                }
        except Exception:
            pass

    try:
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1, "language": "en", "format": "json"},
            timeout=10,
        ).json()
        results = geo.get("results") or []
        if not results:
            return False, f"Could not find location '{city}'."
        loc = results[0]
        w = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": loc["latitude"],
                "longitude": loc["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,weather_code",
            },
            timeout=10,
        ).json()
        cur = w.get("current", {})
        code_map = {
            0: "Clear Sky", 1: "Mainly Clear", 2: "Partly Cloudy", 3: "Overcast",
            45: "Fog", 48: "Rime Fog", 51: "Light Drizzle", 61: "Light Rain",
            63: "Moderate Rain", 65: "Heavy Rain", 71: "Snow", 80: "Rain Showers",
            95: "Thunderstorm",
        }
        return True, {
            "city": f"{loc['name']}, {loc.get('country', '')}".strip(", "),
            "temp": cur.get("temperature_2m"),
            "feels_like": cur.get("apparent_temperature"),
            "humidity": cur.get("relative_humidity_2m"),
            "wind": cur.get("wind_speed_10m"),
            "desc": code_map.get(cur.get("weather_code", 0), "Clear"),
            "source": "Open-Meteo",
        }
    except Exception as exc:
        return False, f"Weather lookup failed: {exc}"


def fetch_news(category: str, api_key: str = "") -> list[dict]:
    """Fetch top headlines via NewsAPI (if key given) or Google News RSS fallback."""
    if api_key:
        try:
            resp = requests.get(
                "https://newsapi.org/v2/top-headlines",
                params={"country": "in", "category": category, "apiKey": api_key},
                timeout=10,
            ).json()
            articles = resp.get("articles") or []
            if articles:
                return [
                    {
                        "title": a.get("title", "Untitled"),
                        "url": a.get("url", ""),
                        "source": (a.get("source") or {}).get("name", "NewsAPI"),
                    }
                    for a in articles[:8]
                ]
        except Exception:
            pass

    topic_map = {
        "business": "BUSINESS",
        "entertainment": "ENTERTAINMENT",
        "health": "HEALTH",
        "science": "SCIENCE",
        "sports": "SPORTS",
        "technology": "TECHNOLOGY",
    }
    topic = topic_map.get(category, "TECHNOLOGY")
    rss_url = f"https://news.google.com/rss/headlines/section/topic/{topic}?hl=en-IN&gl=IN&ceid=IN:en"
    try:
        xml_text = requests.get(rss_url, timeout=10).text
        root = ET.fromstring(xml_text)
        items = []
        for item in root.findall(".//item")[:8]:
            title = item.findtext("title", default="Untitled")
            link = item.findtext("link", default="")
            src = item.findtext("source", default="Google News")
            items.append({"title": title, "url": link, "source": src})
        return items
    except Exception:
        return []


def translate_text(text: str, dest: str) -> str:
    """Translate text into destination language code using googletrans."""
    if not TRANS_OK:
        raise RuntimeError("googletrans package is not available.")
    translator = Translator()
    res = translator.translate(text, src="auto", dest=dest)
    if inspect.isawaitable(res):
        res = asyncio.run(res)
    return res.text


def ask_gemini(prompt: str, api_key: str) -> str:
    """Generate a conversational answer via Gemini if configured."""
    if not GENAI_OK:
        return "Google Generative AI package is not installed."
    if not api_key:
        return ""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")
    resp = model.generate_content(
        f"You are YARIS (Jarvis), a helpful and concise AI personal assistant. User query: {prompt}"
    )
    return resp.text


def route_assistant_command(cmd: str, gemini_key: str, weather_key: str) -> str:
    """Route natural-language commands to built-in YARIS modules or Gemini AI."""
    low = cmd.lower().strip()

    if any(k in low for k in ("hello", "hi", "hey", "arise")):
        hour = datetime.datetime.now().hour
        greeting = "Good morning" if hour < 12 else ("Good afternoon" if hour < 17 else "Good evening")
        return f"{greeting}! I am YARIS, your AI assistant. Ask me for the time, weather, Wikipedia facts, translations, news, or anything else."

    if "time" in low:
        return f"The current time is {datetime.datetime.now().strftime('%I:%M %p (%H:%M)')}."

    if "date" in low or "today" in low:
        return f"Today is {datetime.datetime.now().strftime('%A, %B %d, %Y')}."

    if "weather" in low or "temperature" in low:
        city = low
        for tok in ("weather", "temperature", "what is the", "whats the", "in", "for", "at"):
            city = city.replace(tok, " ")
        city = " ".join(city.split()) or "Greater Noida"
        ok, info = fetch_weather(city, weather_key)
        if ok:
            return (
                f"Weather in **{info['city']}**: {info['temp']}°C ({info['desc']}), "
                f"feels like {info['feels_like']}°C, humidity {info['humidity']}%, wind {info['wind']} km/h."
            )
        return str(info)

    if "wikipedia" in low or low.startswith("who is ") or low.startswith("what is "):
        query = low
        for tok in ("wikipedia", "search", "who is", "what is", "tell me about"):
            query = query.replace(tok, " ")
        query = " ".join(query.split())
        if query:
            try:
                summary = wikipedia.summary(query, sentences=3, auto_suggest=True)
                return f"**Wikipedia — {query.title()}:**\n\n{summary}"
            except Exception as exc:
                return f"Wikipedia lookup didn't find an exact match for '{query}': {exc}"

    if gemini_key:
        try:
            return ask_gemini(cmd, gemini_key)
        except Exception as exc:
            return f"Gemini request failed: {exc}"

    return (
        "I didn't match a built-in command (`time`, `date`, `weather in <city>`, `wikipedia <topic>`). "
        "Add a **Gemini API Key** in the sidebar to enable open-ended AI conversation, or explore the Weather, News, Translator, and Games tabs!"
    )


# ---------------- Sidebar ----------------
st.sidebar.title("🤖 YARIS Controls")
gemini_key = st.sidebar.text_input(
    "Gemini API Key (optional)",
    value=get_secret("GEMINI_API_KEY"),
    type="password",
    help="Enables general AI chat in the Assistant Console.",
)
weather_key = st.sidebar.text_input(
    "OpenWeather API Key (optional)",
    value=get_secret("OPENWEATHER_API_KEY"),
    type="password",
    help="Optional — falls back to Open-Meteo if left blank.",
)
news_key = st.sidebar.text_input(
    "NewsAPI Key (optional)",
    value=get_secret("NEWS_API_KEY"),
    type="password",
    help="Optional — falls back to Google News RSS if left blank.",
)
voice_reply = st.sidebar.checkbox("Speak assistant replies (Audio TTS)", value=True)

st.sidebar.divider()
st.sidebar.caption("Desktop voice mode (`jarvis.py`) is included in the repository for local Windows automation.")


# ---------------- Header ----------------
st.title("🤖 Project YARIS — AI Personal Assistant")
st.caption("Web Command Console · Live Weather & News · Wikipedia & Translator · Mini-Games · Windows Voice Mode")

tab_chat, tab_wn, tab_tools, tab_games, tab_desktop = st.tabs(
    ["💬 Assistant Console", "🌤️ Weather & News", "🌐 Translator & Wikipedia", "🎮 Mini-Games", "🖥️ Desktop Voice Mode"]
)

# ================= TAB 1: ASSISTANT CONSOLE =================
with tab_chat:
    if "yaris_messages" not in st.session_state:
        st.session_state["yaris_messages"] = [
            {
                "role": "assistant",
                "content": "Hello! I am **YARIS**. Try asking: *'What is the weather in Delhi?'*, *'Wikipedia Alan Turing'*, *'What time is it?'*, or anything else.",
            }
        ]

    for i, msg in enumerate(st.session_state["yaris_messages"]):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if i == len(st.session_state["yaris_messages"]) - 1 and msg["role"] == "assistant":
                tts_text = st.session_state.pop("pending_tts_text", None)
                if tts_text:
                    safe_text = json.dumps(tts_text[:500])
                    components.html(
                        f"""<script>
                        const synth = window.parent?.speechSynthesis || window.speechSynthesis;
                        if (synth) {{
                            synth.cancel();
                            const u = new SpeechSynthesisUtterance({safe_text});
                            synth.speak(u);
                        }}
                        </script>""",
                        height=0,
                    )

    typed_prompt = st.chat_input("Type a command or question for YARIS...")
    voice_audio = st.audio_input("Speak a voice command (microphone)") if SR_OK else None

    user_prompt = typed_prompt
    if not user_prompt and voice_audio is not None:
        audio_bytes = voice_audio.getvalue()
        if st.session_state.get("last_voice_len") != len(audio_bytes):
            st.session_state["last_voice_len"] = len(audio_bytes)
            try:
                with st.spinner("Listening & transcribing..."):
                    user_prompt = transcribe_audio_bytes(audio_bytes)
            except Exception as exc:
                st.warning(f"Could not recognize speech: {exc}")

    if user_prompt:
        st.session_state["yaris_messages"].append({"role": "user", "content": user_prompt})
        reply = route_assistant_command(user_prompt, gemini_key, weather_key)
        st.session_state["yaris_messages"].append({"role": "assistant", "content": reply})
        if voice_reply:
            st.session_state["pending_tts_text"] = reply
        st.rerun()

# ================= TAB 2: WEATHER & NEWS =================
with tab_wn:
    col_w, col_n = st.columns(2)

    with col_w:
        st.subheader("🌤️ Live Weather")
        city_input = st.text_input("City", value="Greater Noida")
        if st.button("Check Weather", type="primary"):
            ok, data = fetch_weather(city_input, weather_key)
            if ok:
                st.success(f"**{data['city']}** · {data['desc']} *(via {data['source']})*")
                m1, m2, m3 = st.columns(3)
                m1.metric("Temperature", f"{data['temp']} °C")
                m2.metric("Feels Like", f"{data['feels_like']} °C")
                m3.metric("Humidity", f"{data['humidity']} %")
            else:
                st.error(data)

    with col_n:
        st.subheader("📰 Top Headlines")
        cat = st.selectbox("Category", ["technology", "business", "science", "sports", "health", "entertainment"])
        if st.button("Fetch Latest News", type="primary"):
            articles = fetch_news(cat, news_key)
            if not articles:
                st.warning("No headlines could be retrieved right now.")
            else:
                for art in articles:
                    st.markdown(f"- **[{art['title']}]({art['url']})** — *{art['source']}*")

# ================= TAB 3: TRANSLATOR & WIKIPEDIA =================
with tab_tools:
    c_tr, c_wk = st.columns(2)

    with c_tr:
        st.subheader("🌐 Language Translator")
        src_text = st.text_area("Text to translate", value="Hello, how can I help you today?")
        lang_options = {f"{name.title()} ({code})": code for code, name in sorted(LANGUAGES.items(), key=lambda kv: kv[1])}
        default_idx = list(lang_options.values()).index("es") if "es" in lang_options.values() else 0
        chosen_label = st.selectbox("Target language", list(lang_options.keys()), index=default_idx)
        target_code = lang_options[chosen_label]
        if st.button("Translate", type="primary"):
            try:
                translated = translate_text(src_text, target_code)
                st.success(translated)
                if voice_reply:
                    safe_tr = json.dumps(translated[:500])
                    safe_lang = json.dumps(target_code)
                    components.html(
                        f"""<script>
                        const synth = window.parent?.speechSynthesis || window.speechSynthesis;
                        if (synth) {{
                            synth.cancel();
                            const u = new SpeechSynthesisUtterance({safe_tr});
                            u.lang = {safe_lang};
                            const voices = synth.getVoices();
                            const match = voices.find(v => v.lang.toLowerCase().startsWith({safe_lang}.toLowerCase()));
                            if (match) u.voice = match;
                            synth.speak(u);
                        }}
                        </script>""",
                        height=0,
                    )
            except Exception as exc:
                st.error(f"Translation failed: {exc}")

    with c_wk:
        st.subheader("📚 Wikipedia Quick Search")
        wiki_query = st.text_input("Topic", value="Artificial intelligence")
        sentences = st.slider("Summary sentences", 1, 6, 3)
        if st.button("Search Wikipedia", type="primary"):
            try:
                page = wikipedia.page(wiki_query, auto_suggest=True)
                summary = wikipedia.summary(wiki_query, sentences=sentences, auto_suggest=True)
                st.markdown(f"### {page.title}")
                st.write(summary)
                st.markdown(f"[Read full article on Wikipedia]({page.url})")
            except Exception as exc:
                st.error(f"Wikipedia lookup failed: {exc}")

# ================= TAB 4: MINI-GAMES =================
with tab_games:
    g1, g2 = st.columns(2)

    with g1:
        st.subheader("❌⭕ Tic-Tac-Toe (vs YARIS)")
        if "ttt_board" not in st.session_state:
            st.session_state["ttt_board"] = [""] * 9
            st.session_state["ttt_winner"] = None

        def check_ttt(board):
            wins = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
            for a, b, c in wins:
                if board[a] and board[a] == board[b] == board[c]:
                    return board[a]
            if all(board):
                return "Draw"
            return None

        board = st.session_state["ttt_board"]
        for r in range(3):
            cols = st.columns(3)
            for c in range(3):
                idx = r * 3 + c
                label = board[idx] if board[idx] else " "
                if cols[c].button(label, key=f"ttt_{idx}", use_container_width=True, disabled=bool(board[idx] or st.session_state["ttt_winner"])):
                    board[idx] = "X"
                    w = check_ttt(board)
                    if w is None:
                        empty = [i for i, v in enumerate(board) if not v]
                        if empty:
                            board[random.choice(empty)] = "O"
                            w = check_ttt(board)
                    st.session_state["ttt_winner"] = w
                    st.rerun()

        if st.session_state["ttt_winner"]:
            w = st.session_state["ttt_winner"]
            if w == "Draw":
                st.info("It's a Draw!")
            elif w == "X":
                st.success("You win!")
            else:
                st.warning("YARIS wins!")
        if st.button("Reset Tic-Tac-Toe"):
            st.session_state["ttt_board"] = [""] * 9
            st.session_state["ttt_winner"] = None
            st.rerun()

    with g2:
        st.subheader("✊✋✌️ Rock Paper Scissors")
        if "rps_score" not in st.session_state:
            st.session_state["rps_score"] = {"You": 0, "YARIS": 0, "Draws": 0}
        user_pick = st.radio("Your move", ["Rock", "Paper", "Scissors"], horizontal=True)
        if st.button("Play Round", type="primary"):
            bot_pick = random.choice(["Rock", "Paper", "Scissors"])
            if user_pick == bot_pick:
                st.session_state["rps_score"]["Draws"] += 1
                st.info(f"Both chose **{bot_pick}** — Draw!")
            elif (user_pick, bot_pick) in {("Rock", "Scissors"), ("Paper", "Rock"), ("Scissors", "Paper")}:
                st.session_state["rps_score"]["You"] += 1
                st.success(f"YARIS chose **{bot_pick}** — You win!")
            else:
                st.session_state["rps_score"]["YARIS"] += 1
                st.error(f"YARIS chose **{bot_pick}** — YARIS wins!")

        sc = st.session_state["rps_score"]
        st.metric("Scoreboard (You / YARIS / Draws)", f"{sc['You']} / {sc['YARIS']} / {sc['Draws']}")

# ================= TAB 5: DESKTOP VOICE MODE =================
with tab_desktop:
    st.subheader("🖥️ Windows Desktop Voice Assistant (`jarvis.py`)")
    st.write(
        "Project YARIS also includes a full local Windows voice-controlled desktop assistant (`jarvis.py`) "
        "powered by **SpeechRecognition**, **pyttsx3 (SAPI5)**, **PyAutoGUI**, and **PyWhatKit**."
    )
    st.markdown(
        """
**Desktop Capabilities:**
- Voice wake & password-protected startup (`password.txt` / `YARIS_PASSWORD`)
- Open/close Windows apps & websites (`Dictapp.py`, `pyautogui`)
- YouTube playback voice controls (`play`, `pause`, `mute`, `volume up/down`, `next`)
- WhatsApp message automation (`whatsapp.py`)
- Desktop screenshots, camera capture, reminders (`Remember.txt`), and alarms (`alarm.py`)

**Run Locally on Windows:**
```bash
pip install -r requirements-desktop.txt
cp .env.example .env   # add your optional API keys
python jarvis.py
```
"""
    )
