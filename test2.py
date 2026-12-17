import google.generativeai as genai
import speech_recognition as sr
import datetime
import wikipedia
import pywhatkit
import webbrowser
import pyttsx3
import plyer
import requests
from bs4 import BeautifulSoup
import speedtest
import speedtest_cli
import random
import pyautogui
import os
import platform
from Tictac import tictactoe
import openai

# Google Generative AI Configuration (API Key needed)
genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-1.5-flash")

# Initialize Text-to-Speech Engine
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)

def speak(audio):
    """Function to convert text to speech."""
    engine.say(audio)
    engine.runAndWait()

def listen():
    """Function to listen to voice input."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except Exception as e:
            print("Sorry, I did not understand. Say that again.")
            return ""
        except sr.RequestError:
            print("Could not request results; check your internet connection.")
            return ""

def generate_ai_response(prompt):
    """Function to get a response from the Google Generative AI model."""
    try:
        response = model.generate_content(f"{prompt}")
        return response.text
    except Exception as e:
        print(f"Error generating response: {e}")
        return "Sorry, I couldn't process your request."

def execute_command(command):
    import pyautogui

    if 'time' in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The current time is {current_time}")

    # GREET ME
    elif "arise" in command:
        from GreetMe import greetMe
        greetMe()

    elif 'open google' in command:
        webbrowser.open("google.com")

    elif 'open youtube' in command:
        webbrowser.open("youtube.com")

    # SEARCHING FROM WEB
    elif "google" in command:
        from SearchNow import searchGoogle
        searchGoogle(command)

    elif "youtube" in command:
        from SearchNow import searchYoutube
        searchYoutube(command)

    elif "wikipedia" in command:
        from SearchNow import searchWikipedia
        searchWikipedia(command)

    elif "temperature" in command:
        from SearchNow import Temperature
        Temperature(command)

    elif "weather" in command:
        from SearchNow import Weather
        Weather(command)

    # OPEN ANY APP 
    elif "open" in command:
         from Dictapp import openappweb
         openappweb(command)
    elif "close" in command:
         from Dictapp import closeapp
         closeapp(command)

    # WHATSAPP FUNCTION
    elif "whatsapp" in command:
            from whatsapp import sendMessage
            sendMessage()

    # YOUTUBE CONTROLS
    elif "pause" in command:
            pyautogui.press("k")
            speak("Video paused")
    elif "play" in command:
            pyautogui.press("k")
            speak("Video played")
    elif "mute" in command:
            pyautogui.press("m")
            speak("Video muted")

    elif "volume up" in command:
            from keyboard import volumeup
            speak("Turning volume up, sir")
            volumeup()
    elif "volume down" in command:
            from keyboard import volumedown
            speak("Turning volume down, sir")
            volumedown
    
    # MANAGEMENT
    elif "remember that" in command:
        rememberMessage = command.replace("remember that"," ")
        rememberMessage = command.replace("jarvis","")
        speak("You told me to remember that" + rememberMessage)
        remember = open("Remember.txt","a")
        remember.write(rememberMessage)
        remember.close()

    elif "what do you remember" in command:
        remember = open("Remember.txt","r")
        speak("You told me to remember that" + remember.read())

    elif "set an alarm" in command:
            print("Input time example:- 10 and 10 and 10")
            speak("Set the time")
            a = input("Please tell the time :- ")
            alarm(a)
            speak("Done, sir")

    # CALCULATOR
    elif "calculate" in command:
        from Calculatenumbers import WolfRamAlpha
        from Calculatenumbers import Calc
        command = command.replace("calculate","")
        command = command.replace("jarvis","")
        Calc(command)

    # INTERNET SPEEDTEST
    elif "internet speed" in command:
        wifi = speedtest.Speedtest()
        upload_net = wifi.upload()/1048576  # Megabyte = 1024*1024 Bytes
        download_net = wifi.download()/1048576
        print("Wifi Upload Speed is", upload_net)
        print("Wifi download speed is", download_net)
        speak(f"Wifi download speed is {download_net}")
        speak(f"Wifi upload speed is {upload_net}")

    # PLAYLIST IN YT   
    elif "tired" in command:
        speak("Playing your favourite songs, sir")
        a = (1, 2, 3)
        b = random.choice(a)
        if b == 1:
            webbrowser.open("https://youtu.be/jQGqtCalg9Y?si=XCgT8T9jNfy-4qOs")
        if b == 2:
            webbrowser.open("https://youtu.be/2SUwOgmvzK4?si=VxQxh--wt_ZGlg20")
        if b == 3:
            webbrowser.open("https://youtube.com/shorts/fuDyQ-CmQZ0?si=fFifLOrar3y-SKI7")

    # BASICS CHATS WITH JARVIS    
    elif 'hello' in command:
        speak("Hello! How can I assist you?")
    elif "good" in command:
        speak("Good to hear sir")
    elif "bad" in command:
        speak("Sorry sir ,I will try my best from next time") 
    elif "how r u" in command:
        speak("Perfect! sir")   

    # HOTWORD DETECTION
    elif "jarvis sleep" in command:
        speak("As you say my lord!")   
        exit()

    elif "shutdown the system" in command:
        speak("Are you sure you want to shutdown?")
        confirmation = listen()  # Listen for "yes" or "no"
        
        if "yes" in confirmation:
            speak("Shutting down the system now.")
            os.system("shutdown /s /f /t 1")
        elif "no" in confirmation:
            speak("Shutdown cancelled.")
        else:
            speak("I didn't catch that. Please say yes or no.")

    # CHANGE PASSWORD
    elif "change password" in command:       
        speak("What's the new password?")
        new_pw = input("Enter the new password: ")
        new_password = open("password.txt", "w")
        new_password.write(new_pw)
        new_password.close()
        speak("Done sir")
        speak(f"Your new password is {new_pw}")  # NEW password 

    # IPL SCORE
    elif "ipl score" in command:                          # LIVE IPL SCORE FUNCTION
        from plyer import notification  # pip install plyer
        import requests  # pip install requests
        from bs4 import BeautifulSoup  # pip install bs4
        url = "https://www.cricbuzz.com/"
        page = requests.get(url)
        soup = BeautifulSoup(page.text, "html.parser")
        team1 = soup.find_all(class_="cb-ovr-flo cb-hmscg-tm-nm")[0].get_text()
        team2 = soup.find_all(class_="cb-ovr-flo cb-hmscg-tm-nm")[1].get_text()
        team1_score = soup.find_all(class_="cb-ovr-flo")[8].get_text()
        team2_score = soup.find_all(class_="cb-ovr-flo")[10].get_text()

        a = print(f"{team1} : {team1_score}")
        b = print(f"{team2} : {team2_score}")

        notification.notify(
            title="IPL SCORE :- ",
            message=f"{team1} : {team1_score}\n {team2} : {team2_score}",
            timeout=15
        )

    elif "screenshot" in command:
        import pyautogui  # pip install pyautogui
        im = pyautogui.screenshot()
        im.save("ss.jpg")

    elif "click photo" in command:
        pyautogui.press("win")
        pyautogui.typewrite("camera")
        pyautogui.press("enter")
        pyautogui.sleep(2)
        speak("SMILE")
        pyautogui.press("enter")  

    elif "translate" in command:
        from translator import translategl
        command = command.replace("jarvis", "")
        command = command.replace("translate", "")
        translategl(command)


    elif "bored" in command:
        speak("Lets play a game, sir!!")
        tt = int(input("Enter 1 for Tic Tac Toe\nEnter 2 for Rock Paper Scissors: "))
        if tt == 1:
            # Tic Tac Toe Game Logic Here
            pass
        elif tt == 2:
            # Rock Paper Scissors Game Logic Here
            pass

# PASSWORD PROTECTION
for i in range(3):      
    a = input("Enter Password to open Jarvis: ")
    pw_file = open("password.txt", "r")
    pw = pw_file.read()
    pw_file.close()
    if (a == pw):
        print("Welcome, sir 😁")
        break
    elif(i == 2 and a != pw):
        exit()
    elif(a != pw):
        print("Try again")  # Password protection

def main():
    speak("Hello, I am Jarvis. How can I assist you today?")
    while True:
        command = listen()
        if command:
            # Get response from AI
            ai_response = generate_ai_response(command)
            speak(ai_response)
            execute_command(command)

def alarm(command):
    timehere = open("Alarmtext.txt", "a")
    timehere.write(command)
    timehere.close()
    os.startfile("alarm.py")
    
if __name__ == "__main__":
    main()