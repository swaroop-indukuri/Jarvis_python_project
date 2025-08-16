import speech_recognition as sr
from google import genai
import pyttsx3
import webbrowser
import Music_playlist

recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()  # reinitialize every time (fix for no sound bug)
    engine.say(text) 
    engine.runAndWait()

def aiProcess(command):
    client = genai.Client(api_key=Paste_Your_API_KEY_Here)
    response = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="what ever i ask for only give simple answers"+command
)
    return(response.text)
def processCommand(c):
    print("Command:", c)
    # speak(f"You said {c}")  # repeats the command we just asked
    if "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com/")
    elif "open google" in c.lower():
        webbrowser.open("https://www.google.com/")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com/")
    elif "open github" in c.lower():
        webbrowser.open("https://www.github.com/")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = Music_playlist.music[song]
        webbrowser.open(link)
    else:
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Jarvis....")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)

            word = recognizer.recognize_google(audio).lower()
            print("You said:", word)

            if "jarvis" in word:  # <-- more flexible
                speak("Yeah?")
                with sr.Microphone() as source:
                    print("Jarvis activated")
                    audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
                    command = recognizer.recognize_google(audio).lower()
                    processCommand(command)

        except sr.WaitTimeoutError:
            continue
        except sr.UnknownValueError:
            continue
        except Exception as e:
            print("Error:", e)
