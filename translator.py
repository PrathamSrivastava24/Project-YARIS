import speech_recognition as sr   #speech to text
import datetime                    #tell abouyt live date and time
import wikipedia                   #open wikepidia and tell knowledge
import pywhatkit                   # use in automating task(youtube google or whatsapp)
import webbrowser                  # open webbrowser
import pyttsx3                     #text to speech               
import plyer                       # using inbuilt software feature like (camera,notification) 
import requests                    # to request data from the server
from bs4 import BeautifulSoup      #use for reading website data
import speedtest                       
import speedtest_cli
import random
import pyautogui                   # help in keyboard and mouse function(video pause)
import os                           #opreating system
import Tictac
from Tictac import tictactoe
import platform                        #used to interact with opreating system


engine=pyttsx3.init("sapi5")
voices=engine.getProperty("voices") #dot is used to access the attribue of this function
engine.setProperty("voice", voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    

def listen():
    recognizer= sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio=recognizer.listen(source)


        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except Exception as e:
            print("Sorry, I did not understand\nSay that again.")
            return ""
        except sr.RequestError:
            print("Could not request results; check your internet connection.")
            return ""





from googletrans import Translator
from googletrans import LANGUAGES


def translategl(command):
    try:
        speak("Sure, sir.")
        print("Available Languages:", LANGUAGES)  # List available languages
        translator = Translator()
        
        speak("CHOOSE THE LANGUAGE IN WHICH YOU WANT TO TRANSLATE")
        # Take input from user for target language
        b = input("Enter the language you want to translate into (use language code): ")
        
        # Check if the entered language code is valid
        if b not in LANGUAGES:
            speak(f"Sorry, I cannot translate into {b}. Please choose a valid language code.")
            return
        
        # Translate the input command to the selected language
        text_to_translate = translator.translate(command, src="auto", dest=b)
        
        # Get the translated text and speak it
        translated_text = text_to_translate.text
        speak(f"The translation is: {translated_text}")
        print(f"Translated text: {translated_text}")
        
    except Exception as e:
        print(f"Error occurred: {e}")  # Print error details for debugging
        speak("Sorry, I encountered an issue while translating. Please try again later.")

