import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
r=sr.Recognizer()
phone_number ={"ravi": "+1234567890","abhi": "+1234567890","Abhishek": "+1234567890"} # Replace with the desired phone number


def speak(command):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.say(command)
    engine.runAndWait()
    engine.stop()
    engine = None
def command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
            command = r.recognize_google(audio)
            command = command.lower()
            print(command)
            speak(command)

            if 'play' in command:
                song = command.replace('play', '')
                speak('playing ' + song)
                pywhatkit.playonyt(song)
            
            #ask date
            if 'date' in command:
                date = datetime.datetime.now().strftime("%d %B %Y")
                speak("Today's date is " + date)

            if "time" in command:
                time = datetime.datetime.now().strftime("%I:%M %p")
                speak("Current time is " + time)
            if "move" in command:
                move = command.replace('move', '')
                speak('move on ' + move)
                pywhatkit.playonyt(move)    
            if 'who is' in command:
                person = command.replace('who is', '')
                info = wikipedia.summary(person, 1)
                print(info)
                speak(info)  
            if "phone number" in command:
                name=list(phone_number)
                for key in name:
                    if key in command:
                        speak(f"{key}'s phone number is {phone_number[key]}")      
    except Exception as e:
        print("Error: " + str(e))    
command()

