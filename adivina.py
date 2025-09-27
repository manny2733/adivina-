import sys
import random
import time
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPalette, QColor

class NumberGuessGame(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎯 Adivina el número secreto")
        self.setGeometry(100, 100, 350, 250)

        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.start_time = time.time()
        self.best_attempts = None
        self.best_time = None

        self.label = QLabel("Adivina un número entre 1 y 100", self)
        self.label.setFont(QFont("Arial", 14))
        self.label.setAlignment(Qt.AlignCenter)

        self.input = QLineEdit(self)
        self.input.setPlaceholderText("Escribe tu número aquí")
        self.input.setAlignment(Qt.AlignCenter)
        self.input.setFont(QFont("Arial", 12))

        self.button = QPushButton("Adivinar", self)
        self.button.setFont(QFont("Arial", 12))
        self.button.clicked.connect(self.check_guess)

        self.feedback = QLabel("", self)
        self.feedback.setFont(QFont("Arial", 12))
        self.feedback.setAlignment(Qt.AlignCenter)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        layout.addWidget(self.feedback)
        self.setLayout(layout)

        self.setStyleSheet("background-color: #f0f8ff;")

    def check_guess(self):
        guess_text = self.input.text()
        if not guess_text.isdigit():
            self.feedback.setText("❌ Eso no es un número válido.")
            self.flash_color("#ffcccc")
            return

        guess = int(guess_text)
        self.attempts += 1

        if guess < self.secret_number:
            self.feedback.setText("🔽 Muy bajo... ¡Sube el número!")
            self.flash_color("#fffacd")
        elif guess > self.secret_number:
            self.feedback.setText("🔼 Muy alto... ¡Baja el número!")
            self.flash_color("#ffe4e1")
        else:
            elapsed = time.time() - self.start_time
            self.feedback.setText("🎉 ¡Correcto!")
            self.flash_color("#98fb98")
            self.show_result(elapsed)

    def show_result(self, elapsed):
        msg = f"🎯 ¡Adivinaste el número!\nIntentos: {self.attempts}\nTiempo: {elapsed:.2f} segundos"

        if self.best_attempts is None or self.attempts < self.best_attempts:
            self.best_attempts = self.attempts
            msg += "\n🏅 ¡Nuevo récord de intentos!"

        if self.best_time is None or elapsed < self.best_time:
            self.best_time = elapsed
            msg += "\n⏱️ ¡Nuevo récord de tiempo!"

        QMessageBox.information(self, "¡Victoria!", msg)
        self.reset_game()

    def reset_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.start_time = time.time()
        self.input.clear()
        self.feedback.setText("Nuevo número generado. ¡Intenta adivinar!")
        self.flash_color("#f0f8ff")

    def flash_color(self, color):
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor(color))
        self.setPalette(palette)

# Si quieres agregar sonidos, puedes usar QSound (requiere archivo .wav):
# from PyQt5.QtMultimedia import QSound
# QSound.play("correct.wav")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = NumberGuessGame()
    game.show()
    sys.exit(app.exec_())