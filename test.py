# import speech_recognition as sr
# import datetime
# import wikipedia 
# import pywhatkit
# import webbrowser
# import pyttsx3
# import plyer
# import requests
# from bs4 import BeautifulSoup
# import speedtest
# import speedtest_cli
# import random
# import pyautogui
# import os
# import Tictac
# from Tictac import tictactoe



# engine=pyttsx3.init("sapi5")
# voices=engine.getProperty("voices")
# engine.setProperty("voice", voices[0].id)

# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()
    

# def listen():
#     recognizer= sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         audio=recognizer.listen(source)


#         try:
#             command = recognizer.recognize_google(audio)
#             print(f"You said: {command}")
#             return command.lower()
#         except Exception as e:
#             print("Sorry, I did not understand\nSay that again.")
#             return ""
#         except sr.RequestError:
#             print("Could not request results; check your internet connection.")
#             return ""


# def execute_command(command):
    
#     if 'time' in command:
#         current_time = datetime.datetime.now().strftime("%H:%M")
#         speak(f"The current time is {current_time}")

#     #GREET ME
#     elif "arise" in command:
#         from GreetMe import greetMe
#         greetMe()

#     elif 'open google' in command:
#         webbrowser.open("google.com")

#     elif 'open youtube' in command:
#         webbrowser.open("youtube.com")

#     #SEARCHING FROM WEB
#     elif "google" in command:
#         from SearchNow import searchGoogle
#         searchGoogle(command)

#     elif "youtube" in command:
#         from SearchNow import searchYoutube
#         searchYoutube(command)

#     elif "wikipedia" in command:
#         from SearchNow import searchWikipedia
#         searchWikipedia(command)

#     elif "temperature" in command:
#         from SearchNow import Temperature
#         Temperature(command)

#     elif "weather" in command:
#         from SearchNow import Weather
#         Weather(command)

#     #OPEN ANY APP 
#     elif "open" in command:
#          from Dictapp import openappweb
#          openappweb(command)
#     elif "close" in command:
#          from Dictapp import closeapp
#          closeapp(command)

#     # elif "open" in command:   #EASY METHOD
#     #     command = command.replace("open","").strip()
#     #     command = command.replace("jarvis","")
#     #     pyautogui.press("win")
#     #     pyautogui.typewrite(command)
#     #     pyautogui.sleep(2)
#     #     pyautogui.press("enter")

#     #WHATSAPP FUNCTION
#     elif "whatsapp" in command:
#             from whatsapp import sendMessage
#             sendMessage()

#     #YOUTUBE CONTOLS
#     elif "pause" in command:
#             pyautogui.press("k")
#             speak("video paused")
#     elif "play" in command:
#             pyautogui.press("k")
#             speak("video played")
#     elif "mute" in command:
#             pyautogui.press("m")
#             speak("video muted")

#     elif "volume up" in command:
#             from keyboard import volumeup
#             speak("Turning volume up, sir")
#             volumeup()
#     elif "volume down" in command:
#             from keyboard import volumedown
#             speak("Turning volume down, sir")
#             volumedown
    
#     #MANAGEMENT
#     elif "remember that" in command:
#         rememberMessage = command.replace("remember that"," ")
#         rememberMessage = command.replace("jarvis","")
#         speak("You told me to remember that"+ rememberMessage)
#         remember = open("Remember.txt","a")
#         remember.write(rememberMessage)
#         remember.close()

#     elif "what do you remember" in command:
#         remember = open("Remember.txt","r")
#         speak("You told me to remember that" + remember.read())

#     elif "set an alarm" in command:
#             print("input time example:- 10 and 10 and 10")
#             speak("Set the time")
#             a = input("Please tell the time :- ")
#             alarm(a)
#             speak("Done,sir")

#     #CALCULATOR
#     elif "calculate" in command:
#         from Calculatenumbers import WolfRamAlpha
#         from Calculatenumbers import Calc
#         command = command.replace("calculate","")
#         command = command.replace("jarvis","")
#         Calc(command)

#     #INTERNET SPEEDTEST
#     elif "internet speed" in command:
#         wifi = speedtest.Speedtest()
#         upload_net = wifi.upload()/1048576             #Megabyte = 1024*1024 Bytes
#         download_net = wifi.download()/1048576
#         print("Wifi Upload Speed is", upload_net )
#         print("Wifi download speed is",download_net)
#         speak(f"Wifi download speed is {download_net}")
#         speak(f"Wifi upload speed is {upload_net}")

#      #PLAYLIST IN YT   
#     elif "tired" in command:
#         speak("Playing your favourite songs, sir")
#         a = (1,2,3)
#         b = random.choice(a)
#         if b==1:
#             webbrowser.open("https://youtu.be/jQGqtCalg9Y?si=XCgT8T9jNfy-4qOs")
#         if b==2:
#             webbrowser.open("https://youtu.be/2SUwOgmvzK4?si=VxQxh--wt_ZGlg20")
#         if b==3:
#              webbrowser.open("https://youtube.com/shorts/fuDyQ-CmQZ0?si=fFifLOrar3y-SKI7")

#     #BASICS CHATS WITH JARVIS    
#     elif 'hello' in command:
#         speak("Hello! How can I assist you?")
#     elif "good" in command:
#         speak("Good to hear sir")
#     elif "bad" in command:
#         speak("Sorry sir ,I will try my best from next time") 
#     elif "how r u" in command:
#         speak("Perfect! sir")   

#     #HOTWARD DETECTION

#     elif "jarvis sleep" in command:
#         speak("As you say my lord!")   
#         exit()

        
#     elif "shutdown the system" in command:
#         speak("Are you sure you want to shutdown?")
#         confirmation = listen()  # Listen for "yes" or "no"
#         if "yes" in confirmation:
#             speak("Shutting down the system now.")
#             os.system("shutdown /s /t 1")
#         elif "no" in confirmation:
#             speak("Shutdown cancelled.")
#         else:
#             speak("I didn't catch that. Please say yes or no.")
  

#     #CHANGE PASSWORD
#     elif "change password" in command:       
#         speak("whats the new password")
#         new_pw = input("enter the new password: ")
#         new_password = open("password.txt","w")
#         new_password.write(new_pw)
#         new_password.close()
#         speak("done sir")
#         speak(f"Your new password is{new_pw}")  #NEWpassword 

#     #IPL SCORE
#     elif "ipl score" in command:                          #LIVE IPL SCORE FUNCTION
#         # webbrowser.open("cricbuzz.com")
#     # elif "ipl score" in command:
#         from plyer import notification  #pip install plyer
#         import requests #pip install requests
#         from bs4 import BeautifulSoup #pip install bs4
#         url = "https://www.cricbuzz.com/"
#         page = requests.get(url)
#         soup = BeautifulSoup(page.text,"html.parser")
#         team1 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[0].get_text()
#         team2 = soup.find_all(class_ = "cb-ovr-flo cb-hmscg-tm-nm")[1].get_text()
#         team1_score = soup.find_all(class_ = "cb-ovr-flo")[8].get_text()
#         team2_score = soup.find_all(class_ = "cb-ovr-flo")[10].get_text()

#         a = print(f"{team1} : {team1_score}")
#         b = print(f"{team2} : {team2_score}")

#         notification.notify(
#             title = "IPL SCORE :- ",
#             message = f"{team1} : {team1_score}\n {team2} : {team2_score}",
#             timeout = 15
#         )
#     elif "screenshot" in command:
#         import pyautogui #pip install pyautogui
#         im = pyautogui.screenshot()
#         im.save("ss.jpg")

#     elif "click photo" in command:
#         pyautogui.press("super")
#         pyautogui.typewrite("camera")
#         pyautogui.press("enter")
#         pyautogui.sleep(2)
#         speak("SMILE")
#         pyautogui.press("enter")  

#     elif "translate" in command:
#         from translator import translategl
#         command=command.replace("jarvis","")
#         command=command.replace("translate","")
#         translategl(command)


#     elif "bored" in command:
#         speak("lets play game sir!!")
#         tt=int(input("Enter 1 for tic tac toe\nEnter 2 for rock paper scissors: "))
#         if tt==1:
        
#             def sum(a,b,c):
#                 return a+b+c


#             def printBoard(xState,zState):
                
#                 zero='X' if xState[0] else ('0' if zState[0] else 0)
#                 one = 'X' if xState[1] else ('0' if zState[1] else 1)
#                 two = 'X' if xState[2] else ('0' if zState[2] else 2)
#                 three ='X' if xState[3] else ('0' if zState[3] else 3)
#                 four = 'X' if xState[4] else ('0' if zState[4] else 4)
#                 five = 'X' if xState[5] else ('0' if zState[5] else 5)
#                 six =  'X' if xState[6] else ('0' if zState[6] else 6)
#                 seven = 'X' if xState[7] else ('0' if zState[7] else 7)
#                 eight = 'X' if xState[8] else ('0' if zState[8] else 8)
#                 print(f"{zero} | {one} | {two}")
#                 print(f"--|---|---")
#                 print(f"{three} | {four} | {five}")
#                 print(f"--|---|---")
#                 print(f"{six} | {seven} | {eight}")
                

#             def checkWin(xState,zState):
#                 wins = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,6],[2,4,6]] 
#                 for win in wins:
#                     if(sum(xState[win[0]], xState[win[1]],xState[win[2]])==3):
#                         print("X won the match")
#                         return 1
#                     if(sum(zState[win[0]], zState[win[1]],zState[win[2]])==3):
#                         print("0 won the match")
#                         return 0
#                 return -1
#             if __name__ == "__main__":
#                 xState = [0,0,0,0,0,0,0,0,0]
#                 zState = [0,0,0,0,0,0,0,0,0]
#                 turn =1 #1 for x and 0 for 0
                
#                 print("welcome to tic ace toe")
#                 while(True):
#                     printBoard(xState,zState)
#                     if(turn==1):
#                         print("X's chance")
#                         value = int(input("please enter value: "))
#                         xState[value] = 1
                        
#                     else:
#                         print("0's chance")
#                         value = int(input("please enter the value "))
#                         zState[value] = 1
#                         cWin = checkWin(xState,zState)
#                         if (cWin!=-1):
#                             print("Match over")
#                             break
#                     turn = 1-turn 

#         elif tt==2:
            
#             speak("Lets Play ROCK PAPER SCISSORS !!")
#             print("LETS PLAYYYYYYYYYYYYYY")
#             i = 0
#             Me_score = 0
#             Com_score = 0
#             while(i<5):
#                 choose = ("rock","paper","scissors") #Tuple
#                 com_choose = random.choice(choose)
#                 # command = takeCommand().lower()
#                 if (command == "rock"):
#                     if (com_choose == "rock"):
#                         speak("ROCK")
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                     elif (com_choose == "paper"):
#                         speak("paper")
#                         Com_score += 1
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                     else:
#                         speak("Scissors")
#                         Me_score += 1
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")

#                 elif (command == "paper" ):
#                     if (com_choose == "rock"):
#                         speak("ROCK")
#                         Me_score += 1
#                         print(f"Score:- ME :- {Me_score+1} : COM :- {Com_score}")

#                     elif (com_choose == "paper"):
#                         speak("paper")
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                     else:
#                         speak("Scissors")
#                         Com_score += 1
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")

#                 elif (command == "scissors" or command == "scissor"):
#                     if (com_choose == "rock"):
#                         speak("ROCK")
#                         Com_score += 1
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                     elif (com_choose == "paper"):
#                         speak("paper")
#                         Me_score += 1
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                     else:
#                         speak("Scissors")
#                         print(f"Score:- ME :- {Me_score} : COM :- {Com_score}")
#                 i += 1
            
#             print(f"FINAL SCORE :- ME :- {Me_score} : COM :- {Com_score}")
            
# #PASSWORD PROTECTION
# for i in range(3):      
#     a = input("Enter Password to open jarvis: ")
#     pw_file = open("password.txt","r")
#     pw = pw_file.read()
#     pw_file.close()
#     if (a==pw):
#         print("welcome sir 😁")
#         break
#     elif(i==2 and a!=pw):
#         exit()
        
#     elif(a!=pw):
#         print("TRY again")  #password protection

# def main():
#     speak("Hello, I am Jarvis. How can I assist you today?")
#     while True:
#         command = listen()
#         if command:
#             execute_command(command)

# def alarm(command):
#     timehere = open("Alarmtext.txt","a")
#     timehere.write(command)
#     timehere.close()
#     os.startfile("alarm.py")
    
# if __name__ == "__main__":
#     main()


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
import random
import pyautogui
import os
import platform

from Tictac import tictactoe
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
model = genai.GenerativeModel("gemini-1.5-flash")

# Initialize pyttsx3 engine for speech output
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def generate_ai_response(prompt):
    """Function to get a response from the Google Generative AI model."""
    try:
        response = model.generate_content(f"{prompt}")
        return response.text
    except Exception as e:
        print(f"Error generating response: {e}")
        return "Sorry, I couldn't process your request."

def ai(a):
    a=listen()
    genai.configure(api_key=os.getenv("GEMINI_API_KEY", ""))
    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(f"{a}")
    return speak(response)

def listen():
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

def shutdown_system():
    # Check the OS platform (Windows, Linux, MacOS)
    system_platform = platform.system().lower()
    
    if system_platform == 'windows':
        # For Windows, use 'shutdown' command
        os.system("shutdown /s /f /t 1")  # /f forces running applications to close
        print("Shutdown command issued.")
        
    elif system_platform == 'linux' or system_platform == 'darwin':
        # For Linux/MacOS, use 'shutdown' command (requires sudo permissions)
        os.system("sudo shutdown now")
        print("Shutdown command issued.")
        
    else:
        print("Unsupported system for shutdown.")

def execute_command(command):
    if 'time' in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The current time is {current_time}")
    
    elif "arise" in command:
        from GreetMe import greetMe
        greetMe()
    
    elif 'open google' in command:
        webbrowser.open("google.com")
    
    elif 'open youtube' in command:
        webbrowser.open("youtube.com")
    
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
    
    elif "open" in command:
        from Dictapp import openappweb
        openappweb(command)
    
    elif "close" in command:
        from Dictapp import closeapp
        closeapp(command)
    
    elif "whatsapp" in command:
        from whatsapp import sendMessage
        sendMessage()
    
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
        volumedown()
    
    elif "remember that" in command:
        rememberMessage = command.replace("remember that", "").strip()
        speak("You told me to remember that" + rememberMessage)
        remember = open("Remember.txt", "a")
        remember.write(rememberMessage)
        remember.close()
    
    elif "what do you remember" in command:
        remember = open("Remember.txt", "r")
        speak("You told me to remember that" + remember.read())
    
    # elif "set an alarm" in command:
    #     print("Input time example: 10 and 10 and 10")
    #     speak("Set the time")
    #     a = input("Please tell the time: ")
    #     alarm(a)
    #     speak("Done, sir")
    
    elif "calculate" in command:
        from Calculatenumbers import WolfRamAlpha
        from Calculatenumbers import Calc
        command = command.replace("calculate", "")
        command = command.replace("jarvis", "")
        Calc(command)
    
    elif "internet speed" in command:
        wifi = speedtest.Speedtest()
        upload_net = wifi.upload() / 1048576  # Megabyte = 1024*1024 Bytes
        download_net = wifi.download() / 1048576
        print("Wifi Upload Speed is", upload_net)
        print("Wifi Download Speed is", download_net)
        speak(f"Wifi download speed is {download_net}")
        speak(f"Wifi upload speed is {upload_net}")
    
    elif "tired" in command:
        speak("Playing your favourite songs, sir")
        a = (1, 2, 3)
        b = random.choice(a)
        if b == 1:
            webbrowser.open("https://youtu.be/jQGqtCalg9Y?si=XCgT8T9jNfy-4qOs")
        elif b == 2:
            webbrowser.open("https://youtu.be/2SUwOgmvzK4?si=VxQxh--wt_ZGlg20")
        elif b == 3:
            webbrowser.open("https://youtube.com/shorts/fuDyQ-CmQZ0?si=fFifLOrar3y-SKI7")
    
    elif "hello" in command:
        speak("Hello! How can I assist you?")
    
    elif "good" in command:
        speak("Good to hear, sir")
    
    elif "bad" in command:
        speak("Sorry, sir. I will try my best from next time")
    
    elif "how r u" in command:
        speak("Perfect, sir!")
    
    elif "jarvis sleep" in command:
        speak("As you say, my lord!")
        exit()
    
    elif "shutdown the system" in command:
        speak("Are you sure you want to shutdown?")
        confirmation = listen()  # Listen for "yes" or "no"
        
        if "yes" in confirmation:
            speak("Shutting down the system now.")
            shutdown_system()
        elif "no" in confirmation:
            speak("Shutdown cancelled.")
        else:
            speak("I didn't catch that. Please say yes or no.")
    
    elif "change password" in command:
        speak("What's the new password?")
        new_pw = input("Enter the new password: ")
        new_password = open("password.txt", "w")
        new_password.write(new_pw)
        new_password.close()
        speak("Done, sir")
        speak(f"Your new password is {new_pw}")
    
    else:
        command = listen()
        if command:
            # Get response from AI
            ai_response = generate_ai_response(command)
            speak(ai_response)
            execute_command(command)



def main():
    speak("Hello, I am Jarvis. How can I assist you today?")
    
    while True:
        command = listen()
        if command:
            execute_command(command)

if __name__ == "__main__":
    main()