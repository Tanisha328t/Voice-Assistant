import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import os
import random
import tkinter as tk
from tkinter import scrolledtext
from threading import Thread

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)

voices = engine.getProperty('voices')

user_name = "friend"
listening = False

quotes = [
    "Believe you can and you're halfway there!",
    "Every day is a second chance!",
    "Keep going, you are getting there!",
    "Success is not final, failure is not fatal: It is the courage to continue that counts.",
    "Dream big and dare to fail!"
]

jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "I'm reading a book about anti-gravity. It's impossible to put down!",
    "What do you call fake spaghetti? An impasta!",
    "Why did the computer catch a cold? Because it forgot to close its Windows!"
]

# Create GUI window
window = tk.Tk()
window.title(" Voice Assistant 🤖")
window.geometry("550x650")
window.config(bg="#222831")

# Display area
output_text = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12), bg="#393E46", fg="#EEEEEE")
output_text.place(x=20, y=20, width=510, height=500)

# Status labels
status_label = tk.Label(window, text="Welcome!", font=("Arial", 14), bg="#222831", fg="#00ADB5")
status_label.place(x=20, y=530)

time_label = tk.Label(window, font=("Arial", 12), bg="#222831", fg="#EEEEEE")
time_label.place(x=400, y=530)

# Background colors list
bg_colors = ["#222831", "#393E46", "#00ADB5", "#FF5722", "#6A1B9A", "#2E7D32"]

def change_background_color():
    new_color = random.choice(bg_colors)
    window.config(bg=new_color)
    status_label.config(bg=new_color)
    time_label.config(bg=new_color)
    listen_button.config(bg=random.choice(bg_colors))
    stop_button.config(bg=random.choice(bg_colors))
    window.after(4000, change_background_color)  # Change every 4 seconds

def update_time():
    now = datetime.datetime.now().strftime("%I:%M:%S %p")
    time_label.config(text=now)
    window.after(1000, update_time)

def speak(text):
    # Randomly choose a voice: male or female
    selected_voice = random.choice(voices)
    engine.setProperty('voice', selected_voice.id)
    
    output_text.insert(tk.END, "Assistant: " + text + "\n")
    output_text.see(tk.END)
    engine.say(text)
    engine.runAndWait()

def greet_user():
    global user_name
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        greet = "Good morning"
    elif 12 <= hour < 18:
        greet = "Good afternoon"
    else:
        greet = "Good evening"
    speak(f"{greet}! I'm your personal voice assistant.")
    speak("Before we begin, may I know your name?")
    status_label.config(text="Waiting for your name...")
    user_name = take_command()
    if user_name:
        speak(f"Nice to meet you, {user_name}! How can I help you today?")
        status_label.config(text=f"Hello, {user_name}!")
    else:
        user_name = "friend"
        speak("No worries! I'll just call you my friend.")
        status_label.config(text="Hello, friend!")

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        speak("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        command = r.recognize_google(audio)
        output_text.insert(tk.END, f"You: {command}\n")
        output_text.see(tk.END)
        return command.lower()
    except sr.UnknownValueError:
        speak("I'm sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        speak("Oops, I'm having trouble connecting to the internet.")
        return ""

def play_music():
    music_folder = "C:/Users/YourUsername/Music"  # Change path to yours
    songs = [song for song in os.listdir(music_folder) if song.endswith(('.mp3', '.wav'))]
    if songs:
        song = random.choice(songs)
        os.startfile(os.path.join(music_folder, song))
        speak(f"Playing music for you, {user_name}. Enjoy!")
    else:
        speak("Sorry, I couldn't find any songs in your music folder.")

def search_google(query):
    speak("Searching on Google...")
    try:
        result = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia, " + result)
    except wikipedia.exceptions.DisambiguationError:
        speak("There are multiple results. Can you please be more specific?")
    except:
        speak("Sorry, I couldn't find anything.")

def tell_joke():
    joke = random.choice(jokes)
    speak(joke)

def random_quote():
    quote = random.choice(quotes)
    speak(quote)

def process_command():
    global listening
    while listening:
        command = take_command()

        if not command:
            continue

        if "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"{user_name}, the current time is {current_time}")

        elif "open google" in command:
            speak("Opening Google for you.")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in command:
            speak("Opening YouTube for you.")
            webbrowser.open("https://www.youtube.com")

        elif "search on google" in command:
            speak("What should I search for on Google?")
            query = take_command()
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                speak(f"Here are the search results for {query} on Google.")

        elif "search on youtube" in command:
            speak("What should I search for on YouTube?")
            query = take_command()
            if query:
                webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
                speak(f"Here are the search results for {query} on YouTube.")

        elif "play music" in command:
            play_music()

        elif "search for" in command or "tell me about" in command:
            query = command.replace("search for", "").replace("tell me about", "")
            search_google(query.strip())

        elif "your name" in command:
            speak("I am your voice assistant, your smart companion.")

        elif "who am i" in command:
            speak(f"You are my amazing user, {user_name}.")

        elif "how are you" in command:
            speak(f"I'm feeling fantastic, {user_name}! Thanks for asking.")

        elif "tell me a joke" in command:
            tell_joke()

        elif "motivate me" in command:
            random_quote()

        elif "exit" in command or "stop" in command or "bye" in command:
            speak(f"It was lovely talking to you, {user_name}. Goodbye!")
            listening = False
            status_label.config(text="Assistant stopped.")
            break

        else:
            speak("Hmm, I'm still learning that. Can you try something else?")

def start_listening():
    global listening
    if not listening:
        listening = True
        status_label.config(text="Listening...")
        thread = Thread(target=process_command)
        thread.start()

def stop_listening():
    global listening
    if listening:
        listening = False
        status_label.config(text="Assistant stopped.")

# Buttons
listen_button = tk.Button(window, text="🎙 Start Listening", font=("Arial", 14), bg="#00ADB5", fg="white", command=start_listening)
listen_button.place(x=100, y=580, width=150, height=50)

stop_button = tk.Button(window, text="🛑 Stop Listening", font=("Arial", 14), bg="#FF5722", fg="white", command=stop_listening)
stop_button.place(x=300, y=580, width=150, height=50)

# Start
update_time()
change_background_color()
threading_greet = Thread(target=greet_user)
threading_greet.start()

window.mainloop()

