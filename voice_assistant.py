import webbrowser
import urllib.parse
import datetime
import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Initialize speech recognition
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("\nListening... Speak now!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please repeat.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""


# Start voice assistant
speak("Hello! Welcome to your Python Voice Assistant.")


while True:
    command = listen()

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif "date" in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak("Today's date is " + current_date)

    elif "stop" in command or "exit" in command:
        speak("Goodbye! Have a nice day.")
        break

    elif command == "":
        continue

    elif "search" in command:
        search_query = command.replace("search for", "")
        search_query = search_query.replace("search", "")
        search_query = search_query.strip()

        if search_query:
            speak("Searching Google for " + search_query)

            url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(search_query)

            webbrowser.open(url)
        else:
            speak("Please tell me what you want to search.")

    else:
        speak("Sorry, I did not understand your command.")
        
