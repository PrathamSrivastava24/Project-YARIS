import os
import pywhatkit
import pyttsx3
import speech_recognition as sr

# Initialize text-to-speech
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def listen(prompt=""):
    """Listen to user's voice and return as text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        if prompt:
            speak(prompt)
        print("Listening...")
        recognizer.pause_threshold = 1
        recognizer.energy_threshold = 300
        audio = recognizer.listen(source, 0, 5)  # listen for 5 sec max

    try:
        command = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please say that again.")
        return listen(prompt)  # retry
    except sr.RequestError:
        speak("Could not request results. Check your internet connection.")
        return ""

def sendMessage():
    # Ask for person
    person_command = listen("Who do you want to message? Say Person 1 or Person 2.")
    
    if "person one" in person_command or "1" in person_command:
        phone = os.getenv("WHATSAPP_CONTACT_1", "")
        person_name = "Person 1"
    elif "person two" in person_command or "2" in person_command:
        phone = os.getenv("WHATSAPP_CONTACT_2", "")
        person_name = "Person 2"
    else:
        speak("Invalid option selected.")
        return

    if not phone:
        speak("Contact phone number is not configured. Please set WHATSAPP_CONTACT_1 or WHATSAPP_CONTACT_2.")
        return

    # Ask for message
    message = listen(f"What message do you want to send to {person_name}?")

    # Send instantly with 30-second delay
    wait_time_seconds = 30
    pywhatkit.sendwhatmsg_instantly(phone, message, wait_time=wait_time_seconds)
    speak(f"Message will be sent to {person_name} in {wait_time_seconds} seconds.")

# Example usage
if __name__ == "__main__":
    sendMessage()
