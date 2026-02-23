import speech_recognition as sr 
import datetime
import subprocess
import pyttsx3
import webbrowser
import wikipedia
import pyautogui  # Import pyautogui for taking screenshots and typing
import sys  # Import sys for cleaner exit
import os  # Import os for volume control

engine=pyttsx3.init()
voices=engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)  # Change to English voice
recognizer=sr.Recognizer()

def save_command(command):
    with open("commands.txt", "a") as file:
        file.write(command + "\n")

def calculate(expression):
    try:
        import ast
        result = ast.literal_eval(expression)
        return result
    except Exception as e:
        return str(e)

def greet_user():
        greeting = "Hello, sir! I am Friday, How can I assist you today?"
        print(greeting)
        engine.say(greeting)
        engine.runAndWait()

def take_screenshot():
    screenshot = pyautogui.screenshot()
    screenshot.save("screenshot.png")
    engine.say("Screenshot taken")
    engine.runAndWait()

def type_result(result):
    pyautogui.typewrite(result)

def list_all_commands():
    commands = (
        "Here are all the commands you can give me: "
        "time, youtube, instagram, whatsapp, hello friday, i m fine, hu r u, thank you, bye, "
        "good morning, good night, good evening, good afternoon, help, about, stop, notepad, rain, "
        "calculate, screenshot, open facebook, open gmail, open amazon, open netflix, open spotify, "
        "open github, open calendar, open maps, open drive, open news, open youtube music, open dictionary, "
        "open quora, open zoom, open calculator, open control panel, open task manager, open command prompt, "
        "open settings, lock computer, shutdown computer, restart computer, open images."
    )
    print(commands)
    engine.say(commands)
    engine.runAndWait()

def handle_command(text):
    text = text.lower()
    print('Your message:', format(text))

    # Save the command
    save_command(text)

    # Confirmation step
    engine.say(f"{text}")
    engine.runAndWait()
    

    if 'chrome' in text:
        a = 'Opening chrome..'
        engine.say(a)
        engine.runAndWait()
        programName = "C:\Program Files\Google\Chrome\Application\chrome.exe"
        subprocess.Popen([programName])
    if 'time' in text:
        time = datetime.datetime.now().strftime('%I:%M %p')
        print(time)
        engine.say(f'The time is {time}')
        engine.runAndWait()
        type_result(time)
    
    if 'youtube' in text:
        a = 'Opening youtube..'
        engine.say(a)
        engine.runAndWait()


    if 'instagram' in text:
        b = 'Opening instagram'
        engine.say(b)
        engine.runAndWait()
        webbrowser.open('www.instagram.com')

    if 'whatsapp' in text:
        b = 'Opening whatsapp'
        engine.say(b)
        engine.runAndWait()
        webbrowser.open('https://web.whatsapp.com/')
        
    if 'hello friday' in text:
        b = 'Hello Sir. How Are you'
        engine.say(b)
        engine.runAndWait() 
    if 'i m fine' in text:
        b = 'Good to hear that sir. How can I help you'
        engine.say(b)
        engine.runAndWait()
    if 'hu r u' in text:
        b = 'I am a desktop assistant created by Mr. Mayank. I am here to help you'
        engine.say(b)
        engine.runAndWait()
    if 'thank you' in text:
        b= 'you are welcome sir . i am always here to help you'
        engine.say(b)
        engine.runAndWait()
    if 'bye' in text:
        b='goodbye sir . have a nice day'
        engine.say(b)
        engine.runAndWait()
    if 'good morning' in text:
        b='good morning sir . have a nice day'
        engine.say(b)
        engine.runAndWait()
    if 'good night' in text:
        b='good night sir . have a nice day'
        engine.say(b)
        engine.runAndWait()
    if 'good evening' in text:
        b='good evening sir . how are you doing'
        engine.say(b)
        engine.runAndWait()           
    if 'good afternoon' in text:
        b='good afternoon sir . how can i help you'
        engine.say(b)
        engine.runAndWait()    
    if 'help' in text:
        b = ('You have initiated a Help command. Here are all the key words. '
             'You can say time to know what is the time. '
             'You can say youtube to open youtube. '
             'You can say whatsapp to open whatsapp. '
             'You can say instagram to open instagram. '
             'You can say about and your subject to know something from wikipedia.')
        engine.say(b)
        engine.runAndWait()
    
    if 'lock' in text:
        a = 'Locking this PC..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('rundll32.exe user32.dll,LockWorkStation')    

                
    if 'about' in text:
        b = f'According to my Artificial Intelligence, Sir, {wikipedia.summary(text)}'
        engine.say(b)
        engine.runAndWait()
        type_result(b)
   
    if 'stop' in text:
        b = 'Stopping the program. Goodbye'
        engine.say(b)
        engine.runAndWait()
        sys.exit()
    
    if 'notepad' in text:
        a = 'Opening Notepad..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen(['notepad.exe'])
  
    if 'rain' in text:
        a = 'Fetching weather information..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.weather.com/')

    if 'calculate' in text:
        expression = text.replace('calculate', '').strip()
        result = calculate(expression)
        response = f'The result is {result}'
        print(response)
        engine.say(response)
        engine.runAndWait()
        type_result(response)

    if 'screenshot' in text:
        take_screenshot()

    if 'open facebook' in text:
        a = 'Opening Facebook..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.facebook.com')

    if 'open gmail' in text:
        a = 'Opening Gmail..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://mail.google.com')

    if 'open amazon' in text:
        a = 'Opening Amazon..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.amazon.com')

    if 'open netflix' in text:
        a = 'Opening Netflix..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.netflix.com')

    if 'open spotify' in text:
        a = 'Opening Spotify..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.spotify.com')

    if 'open github' in text:
        a = 'Opening GitHub..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.github.com')

    if 'open calendar' in text:
        a = 'Opening Calendar..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://calendar.google.com')

    if 'open maps' in text:
        a = 'Opening Google Maps..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://maps.google.com')

    if 'open drive' in text:
        a = 'Opening Google Drive..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://drive.google.com')

    if 'open news' in text:
        a = 'Opening Google News..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://news.google.com')

    if 'open youtube music' in text:
        a = 'Opening YouTube Music..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://music.youtube.com')

    if 'open dictionary' in text:
        a = 'Opening Dictionary..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.dictionary.com')


    if 'open quora' in text:
        a = 'Opening Quora..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://www.quora.com')



    if 'open zoom' in text:
        a = 'Opening Zoom..'
        engine.say(a)
        engine.runAndWait()
        webbrowser.open('https://zoom.us')

    # New commands
    if 'open calculator' in text:
        a = 'Opening Calculator..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('calc.exe')

    if 'open control panel' in text:
        a = 'Opening Control Panel..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('control.exe')

    if 'open task manager' in text:
        a = 'Opening Task Manager..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('taskmgr.exe')

    if 'open command prompt' in text:
        a = 'Opening Command Prompt..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('cmd.exe')

    if 'open settings' in text:
        a = 'Opening Settings..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('settings.exe')
       
    if 'lock computer' in text:
        a = 'Locking the computer..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('rundll32.exe user32.dll,LockWorkStation')

    if 'shutdown computer' in text:
        a = 'Shutting down the computer..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('shutdown /s /t 1')

    if 'restart computer' in text:
        a = 'Restarting the computer..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('shutdown /r /t 1')

    if 'open images' in text:
        a = 'Opening Images..'
        engine.say(a)
        engine.runAndWait()
        subprocess.Popen('explorer.exe shell:PicturesLibrary')

    if 'list' in text or 'what are the commands' in text:
        list_all_commands()
    
def cmd():
    with sr.Microphone() as source:
        print("Clearing background noises...Please wait")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)  # Reduced duration
        print('Ask me anything..')
        recordedaudio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(recordedaudio, language='en-US')  # Corrected language code
        handle_command(text)
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        engine.say("Sorry, I did not understand that.")
        engine.runAndWait()
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        engine.runAndWait()

def main():
    greet_user()
    while True:
        mode = input("Enter 'voice' for voice command or 'text' for text command: ").strip().lower()
        if mode == 'voice':
            cmd()
        elif mode == 'text':
            text = input("Enter your command: ").strip()
            handle_command(text)
        else:
            print("Invalid mode. Please enter 'voice' or 'text'.")

if __name__ == "__main__":
    main()
