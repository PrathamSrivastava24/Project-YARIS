import json
import os
import requests
import pyttsx3

# Initialize speech engine
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def latestnews():
    api_key = os.getenv("NEWS_API_KEY", "")
    if not api_key:
        print("NEWS_API_KEY environment variable is not set.")
        speak("Please set your News API key in the NEWS_API_KEY environment variable.")
        return

    api_dict = {
        "business": f"https://newsapi.org/v2/top-headlines?country=in&category=business&apiKey={api_key}",
        "entertainment": f"https://newsapi.org/v2/top-headlines?country=in&category=entertainment&apiKey={api_key}",
        "health": f"https://newsapi.org/v2/top-headlines?country=in&category=health&apiKey={api_key}",
        "science": f"https://newsapi.org/v2/top-headlines?country=in&category=science&apiKey={api_key}",
        "sports": f"https://newsapi.org/v2/top-headlines?country=in&category=sports&apiKey={api_key}",
        "technology": f"https://newsapi.org/v2/top-headlines?country=in&category=technology&apiKey={api_key}",
    }

    url = None
    speak("Which field news do you want? [business], [health], [technology], [sports], [entertainment], [science]")
    field = input("Type field news that you want: ").lower()

    for key, value in api_dict.items():
        if key.lower() in field:
            url = value
            break

    if not url:
        print("No matching field found.")
        speak("Sorry, no news category matched. Please try again.")
        return

    try:
        response = requests.get(url, timeout=10)
        news = response.json()

        if "articles" in news and news["articles"]:
            speak("Here is the first news.")
            for article in news["articles"]:
                title = article.get("title", "No title available")
                article_url = article.get("url", "No URL available")
                print(f"Title: {title}")
                speak(title)
                print(f"For more info, visit: {article_url}")

                user_input = input("[Press 1 to continue] or [Press 2 to stop]: ")
                if user_input == "2":
                    break
        else:
            speak("Sorry, no articles found.")
            print("No articles found.")
    except Exception as e:
        print(f"Error fetching news: {e}")
        speak("Sorry, there was an error fetching the news. Please try again later.")

    speak("That's all for now!")
