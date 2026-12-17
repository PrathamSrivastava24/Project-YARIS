import os
import pyautogui
import webbrowser
import pyttsx3
from time import sleep

engine=pyttsx3.init("sapi5")

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

dictapp={"commandpromt": "cmd",
          "paint": "paint",
          "word":"winword",
          "excel":"excel",
          "chrome":"chrome",
          "vscode":"code",
          "powerpoint":"poweroint"}

def openappweb(command):
    speak("launching Sir")
    if ".com" in command or ".co.in" in command or ".org" in command:
        command=command.replace("open","")
        command=command.replace("jarvis","")
        command=command.replace("launch","")
        webbrowser.open(f"https:///www.{command}")
    
    else:
        keys=list(dictapp.keys())
        for app in keys:
            if app in command:
                os.system(f"start{dictapp[app]}")

def closeapp(command):
    speak("closing")
    if "one tab" in command:
        pyautogui.hotkey("ctrl","w")
    elif"two tab" in command:
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        speak("all tabs closed")
    elif"3 tab" in command:
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        speak("all tabs closed")
    elif"4 tab" in command:
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        sleep(0.5)
        pyautogui.hotkey("ctrl","w")
        speak("all tabs closed")
    
    else:
        keys= list(dictapp.keys())
        for app in keys:
            if app in command:
                os.system(f"taskkill /f /im {dictapp[app]}.exe")