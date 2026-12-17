# import speech_recognition as sr
# import datetime
# import wikipedia 
# import pywhatkit
# import webbrowser
# import pyttsx3

# engine=pyttsx3.init("sapi5")

# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()
    


# def searchgoogle(command):
#     if "google" in command:
#         import wikipedia as googleScrap
#         command=command.replace("google", "")
#         command=command.replace("search google", "")
#         command=command.replace("jarvis", "")
#         speak("This is what i found on google")

#         try:
#             pywhatkit.search(command)
#             result=googleScrap.summary(command,1)
#             speak(result)
    # 
        # except:
            # speak("could not speak")
            
