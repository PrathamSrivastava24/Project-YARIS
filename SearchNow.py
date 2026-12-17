import speech_recognition as sr
import datetime
import wikipedia 
import pywhatkit
import webbrowser
import pyttsx3

engine=pyttsx3.init("sapi5")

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

def searchGoogle(command):
    if "google" in command:
        import wikipedia as googleScrap
        command=command.replace("google", "")
        command=command.replace("search google", "")
        command=command.replace("jarvis", "")
        speak("This is what i found on google")

        try:
            pywhatkit.search(command)
            result=googleScrap.summary(command,1)
            speak(result)
    
        except:
            speak("could not speak")

def searchYoutube(command):
    if "youtube" in command:
        speak("This is what i found ")
        command=command.replace("search on youtube", "")
        command=command.replace("youtube", "")
        web="https://www.youtube.com/results?search_query=" + command
        webbrowser.open(web)
        pywhatkit.playonyt(command)
        speak("Done, Sir")

def searchWikipedia(command):
    if "wikipedia" in command:
        speak("searching wikipedia..")
        command=command.replace("wikipedia", "")
        command=command.replace("jarvis", "")
        results=wikipedia.summary(command,sentences= 2)
            # pywhatkit.search(command
        speak("According to wikipedia")
        print(results)
        speak(results)