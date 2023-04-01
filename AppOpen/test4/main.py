import sys
import speech_recognition as sr
import webbrowser
import pyttsx3
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit

class VoiceAssistant(QWidget):
    def __init__(self):
        super().__init__()


        # Set up the UI
        self.setWindowTitle('Voice Assistant')
        self.setGeometry(100, 100, 350, 500)
        self.setStyleSheet("background-color: #D1DODO;")

        # Add labels and buttons
        self.label = QLabel(self)
        self.label.setText('Voice Assistant')
        self.label.setFont(QFont("Serif", 16))
        self.label.setStyleSheet("color: #5C4E4E")
        self.label.move(105, 50)
        # self.label.addWidget('red')
        
        self.button = QPushButton('Speak', self)
        self.button.setGeometry(200, 250, 150, 150)
        self.button.setStyleSheet("border-radius : 75; border : 2px solid #988686")
        self.button.setFont(QFont("Serif", 16))
        self.button.move(100, 100)
        self.button.clicked.connect(self.start_recording)

        self.textbox = QLineEdit(self)
        self.textbox.move(35, 300)
        self.textbox.resize(280, 40)

        # Set up the TTS engine
        self.engine = pyttsx3.init()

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
            # Get the weather information using an API and speak it to the user
            weather_url = 'https://www.google.com/search?q=weather'
            webbrowser.get().open(weather_url)
            self.engine.say('Here is the weather information.')
            self.engine.runAndWait()
        
        elif 'time' in command:
            # Get the current time and speak it to the user
            import datetime
            now = datetime.datetime.now()
            time_str = now.strftime('%I:%M')
            self.engine.say('The time is ' + time_str)
            self.engine.runAndWait()

        elif 'date' in command:
            import datetime
            now = datetime.datetime.now()
            date_str = now.strftime('%B %d %Y')
            self.engine.say('The date is ' + date_str)
            self.engine.runAndWait()
        
        elif 'day' in command:
            import datetime
            now = datetime.datetime.now()
            date_str = now.strftime('%A')
            self.engine.say('The day is ' + date_str)
            self.engine.runAndWait()
        
        elif 'music' or 'song' in command:
            # Play some music for the user
            music_url = 'https://www.youtube.com/watch?v=k5mX3NkA7jM' # Change this to your favorite music video!
            webbrowser.get().open(music_url)
            self.engine.say('Playing some music for you.')
            self.engine.runAndWait()
        
        elif 'youtube' in command:
            # Open YouTube
            youtube_url = 'https://www.youtube.com/'
            webbrowser.get().open(youtube_url)
            self.engine.say('Opening YouTube.')
            self.engine.runAndWait()
        
        else:
            self.engine.say('Sorry, I did not understand.')
            self.engine.runAndWait()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = VoiceAssistant()
    window.show()
    sys.exit(app.exec_())
