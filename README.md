# Friday - Desktop Voice Assistant

A simple yet powerful desktop voice assistant built with Python. Friday can help you perform various tasks just by using your voice or text commands. Whether you want to check the time, open your favorite websites, take screenshots, or even control your computer, Friday has got you covered.

---

## What Can Friday Do?

Friday comes packed with a wide range of features designed to make your daily computer use more convenient. You can ask Friday for the current time, and it will not only tell you but also type it out for quick copying. Need to open YouTube, Instagram, WhatsApp, or any other popular platform? Just say the word, and Friday will launch it in your default browser.

The assistant also includes system control capabilities. You can ask Friday to lock your computer, shut it down, or restart it when you need to step away or wrap up your work. For productivity, Friday can open essential Windows applications like Notepad, Calculator, Task Manager, Command Prompt, and Control Panel with simple voice commands.

Additional features include taking screenshots with a single command, performing mathematical calculations, fetching weather information, and even answering general knowledge questions by pulling data from Wikipedia. The assistant also maintains a log of all your commands in a text file for reference.

---

## Getting Started

Before you can start using Friday, you'll need to set up your environment with the required dependencies. This project relies on several Python libraries for speech recognition, text-to-speech, automation, and web browsing.

### Prerequisites

Make sure you have Python 3.7 or higher installed on your system. You'll also need a working microphone for voice commands, though the text input mode works without one.

### Installation Steps

First, clone or download this repository to your local machine. Then, open your terminal or command prompt and navigate to the project directory. Install all the required packages by running:

```bash
pip install speechrecognition pyttsx3 pyautogui wikipedia
```

That's it! Once the installation completes, you're ready to launch Friday.

---

## How to Use Friday

Run the main script using Python:

```bash
python friday.py
```

When Friday starts, it will greet you and ask whether you want to use voice mode or text mode. Simply type "voice" to speak your commands or "text" to type them manually.

### Available Commands

Friday responds to a variety of natural language commands. Here are some examples:

**Basic Interactions:**
- "Hello Friday" — Get a friendly greeting
- "How are you" — Learn about Friday's origin
- "Good morning/afternoon/evening/night" — Receive appropriate time-based greetings
- "Thank you" or "Bye" — End your session politely

**Information & Utilities:**
- "Time" — Get the current time (spoken and typed)
- "Calculate [expression]" — Perform math (e.g., "calculate 25 * 4 + 10")
- "About [topic]" — Get information from Wikipedia
- "Rain" or "Weather" — Check the weather forecast

**Applications & Websites:**
- "YouTube", "Instagram", "WhatsApp", "Facebook", "Gmail", "Amazon", "Netflix", "Spotify", "GitHub", "Quora", "Zoom" — Open respective websites
- "Notepad", "Calculator", "Control Panel", "Task Manager", "Command Prompt", "Settings" — Launch Windows applications
- "Open Calendar", "Open Maps", "Open Drive", "Open News", "Open Dictionary" — Access Google services

**System Control:**
- "Lock computer" — Lock your Windows session
- "Shutdown computer" — Turn off your PC
- "Restart computer" — Reboot your system

**Other Features:**
- "Screenshot" — Capture your screen and save it as screenshot.png
- "Help" or "List commands" — Hear all available commands
- "Stop" — Close Friday and exit the program

---

## Customization Tips

Friday uses the first available voice found on your system for speech output. If you want to use a different voice, you can modify the voice selection line in the code:

```python
engine.setProperty('voice', voices[0].id)  # Change index for different voices
```

You can also add your own custom commands by following the existing pattern in the `handle_command` function. Each command block checks for specific keywords and executes the corresponding action.

---

## Notes & Limitations

Friday uses the Google Speech Recognition API for converting your voice to text, which requires an active internet connection. Text mode works offline but obviously doesn't require microphone access.

The assistant runs in an infinite loop until you say "stop" or "bye" to exit. All commands are logged in a file called `commands.txt` in the same directory, which can be useful for reviewing your session history.

---

## Credits

Friday was created by **Mr. Mayank**. This project was built as a personal desktop assistant to explore the possibilities of Python-based automation and voice recognition technology.

Feel free to fork this repository, add new features, or adapt it to your own needs. If you run into any issues or have suggestions for improvement, drop a message or submit an issue.

---

## License

This project is open source and available for personal use. No specific license restrictions apply unless stated otherwise.