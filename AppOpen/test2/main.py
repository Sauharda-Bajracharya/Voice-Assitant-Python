import sys
import speech_recognition as sr
import webbrowser
import tkinter as tk
import threading
import pyttsx3
from gtts import gTTS
import os
import datetime
from PIL import Image, ImageTk

root = tk.Tk()
root.geometry("350x500")
root.title("Voice Assistant")
root.configure(bg='#222021')

# Create the button and text box
image = Image.open("button2.png")
image = image.resize((150, 150))
photo = ImageTk.PhotoImage(image)
button = tk.Button(root, image=photo, command=lambda: threading.Thread(target=start_recording).start(), bd=0, highlightthickness=0)
button.place(relx=0.5, rely=0.5, anchor="center")
text_box = tk.Text(root, height=2, width=30, bg='#1E1E1E', fg='white', font=("Montserrat", 12))
text_box.pack(pady=10)

def start_recording(self):
        # Set up the speech recognition object
        r = sr.Recognizer()

        # Start recording
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
            print('Listening...')
            audio = r.listen(source)

        # Convert speech to text
        try:
            text = r.recognize_google(audio)
            self.textbox.setText(text)

            # Process the user's command
            self.process_command(text)

        except sr.UnknownValueError:
            print('Could not understand audio')

        except sr.RequestError as e:
            print('Could not request results from Google Speech Recognition service; {0}'.format(e))

def process_command(self, command):
        # Process the user's command here
        if 'weather' in command:
            # Get the weather information using an API and display it to the user
            weather_url = 'https://www.google.com/search?q=weather'
            webbrowser.get().open(weather_url)
            print('Here is the weather information.')
        
        elif 'time' in command:
            # Get the current time and display it to the user
            import datetime
            now = datetime.datetime.now()
            time_str = now.strftime('%H:%M')
            print('The time is', time_str)
        
        elif 'music' in command:
            # Play some music for the user
            music_url = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ' # Change this to your favorite music video!
            webbrowser.get().open(music_url)
            print('Playing some music for you.')
        
        elif 'youtube' in command:
            # Open YouTube
            youtube_url = 'https://www.youtube.com/'
            webbrowser.get().open(youtube_url)
            print('Opening YouTube.')
        
        else:
            print('Sorry, I do not understand your command.')


root.mainloop()
