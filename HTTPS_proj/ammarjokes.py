from PyQt5.QtWidgets import QMainWindow, QApplication, QLabel, QPushButton
from requests import get
from random import choice
import sys

categories = [
    "animal", "career", "celebrity", "dev", "fashion", "food",
    "history", "money", "movie", "music", "political", "religion",
    "science", "sport", "travel"
]

def return_joke():
    response = get(f"https://api.chucknorris.io/jokes/random?category={choice(categories)}")
    data = response.json()

    joke = data["value"]
    joke = joke.replace("Chuck", "Ammar").replace("Norris", "")
    return joke


class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200, 200, 700, 500)
        self.setWindowTitle("Ammar Joke Generator")
        self.initUI()

    def initUI(self):
        # Title label
        ammarjoke_label = QLabel("Ammar Jokes", self)
        ammarjoke_label.setGeometry(180, 20, 400, 80)
        ammarjoke_label.setStyleSheet("font-size:40px; font-weight:bold;")

        # Joke label (empty at first)
        self.joke_label = QLabel("", self)
        self.joke_label.setGeometry(50, 150, 600, 250)
        self.joke_label.setWordWrap(True)  # Allows multi-line text
        self.joke_label.setStyleSheet("font-size:20px;")

        # Button
        button = QPushButton("Generate Joke", self)
        button.setGeometry(250, 420, 200, 50)
        button.setStyleSheet("font-size:20px;")
        button.clicked.connect(self.get_joke)

    def get_joke(self):
        joke = return_joke()
        self.joke_label.setText(joke)  # update existing label instead of creating new one


app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec_())
