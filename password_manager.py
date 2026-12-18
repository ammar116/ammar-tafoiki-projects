from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit, QPushButton
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QFont, QPalette, QColor
import sys
from string import ascii_uppercase, ascii_lowercase, digits, punctuation
from random import choice, randint
from pyperclip import copy


class GlitchLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(parent)
        self.original_text = text
        self.setText(text)
        self.glitch_timer = QTimer()
        self.glitch_timer.timeout.connect(self.glitch_effect)
        self.is_glitching = False

    def start_glitch(self, duration=800):
        if not self.is_glitching:
            self.is_glitching = True
            self.glitch_timer.start(80)
            QTimer.singleShot(duration, self.stop_glitch)

    def stop_glitch(self):
        self.is_glitching = False
        self.glitch_timer.stop()
        self.setText(self.original_text)

    def glitch_effect(self):
        if self.is_glitching:
            glitch_chars = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
            corrupted_text = ""
            for char in self.original_text:
                if char.isalnum() and randint(0, 10) > 8:
                    corrupted_text += choice(glitch_chars)
                else:
                    corrupted_text += char
            self.setText(corrupted_text)


class ModernButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setupStyle()

    def setupStyle(self):
        self.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2c3e50, stop:1 #34495e);
                border: 1px solid #3498db;
                border-radius: 8px;
                color: #ecf0f1;
                font-weight: bold;
                font-size: 12px;
                padding: 4px 8px;
                text-align: center;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3498db, stop:1 #2980b9);
                border: 1px solid #5dade2;
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1f2937, stop:1 #374151);
                border: 1px solid #60a5fa;
            }
        """)


class ModernLineEdit(QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupStyle()

    def setupStyle(self):
        self.setStyleSheet("""
            QLineEdit {
                background: #374151;
                border: 1px solid #6b7280;
                border-radius: 6px;
                color: #f3f4f6;
                font-size: 16px;
                padding: 12px;
                selection-background-color: #3b82f6;
            }
            QLineEdit:focus {
                border: 2px solid #3b82f6;
                background: #4b5563;
            }
        """)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUI()
        self.setupEffects()

    def setupUI(self):
        self.setWindowTitle("Password Manager")
        self.setGeometry(220, 200, 700, 600)
        self.setFixedSize(700, 600)

        # Main title
        self.title_label = GlitchLabel("Password Manager", self)
        self.title_label.setGeometry(50, 30, 600, 60)
        self.title_label.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #3b82f6;
            font-family: 'Segoe UI', Arial, sans-serif;
        """)
        self.title_label.setAlignment(Qt.AlignCenter)

        # Input field
        self.placeholder = ModernLineEdit(self)
        self.placeholder.setGeometry(50, 120, 450, 50)
        self.placeholder.setPlaceholderText("Enter the purpose for the password")

        # Generate button
        self.generatePasswordButton = ModernButton("Generate Password", self)
        self.generatePasswordButton.setGeometry(520, 120, 150, 50)
        self.generatePasswordButton.clicked.connect(self.save_to_textfile)

        # Password display
        self.password_on_window = QLabel("", self)
        self.password_on_window.setGeometry(50, 220, 600, 80)
        self.password_on_window.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #10b981;
            background: #1f2937;
            border: 1px solid #374151;
            border-radius: 8px;
            padding: 20px;
            font-family: 'Consolas', 'Monaco', monospace;
        """)
        self.password_on_window.setAlignment(Qt.AlignCenter)
        self.password_on_window.hide()

        # Copy button
        self.copy_to_clipboard = ModernButton("Copy to Clipboard", self)
        self.copy_to_clipboard.setGeometry(420, 350, 160, 40)
        self.copy_to_clipboard.clicked.connect(self.copy_text)
        self.copy_to_clipboard.hide()

        # Exit button
        self.exit_app = ModernButton("Exit App", self)
        self.exit_app.setGeometry(120, 350, 100, 40)
        self.exit_app.clicked.connect(self.quit)
        self.exit_app.hide()

        # Status bar

    def setupEffects(self):
        # Dark theme background
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #111827, stop:1 #1f2937);
            }
        """)

        # Random glitch effect
        self.glitch_timer = QTimer()
        self.glitch_timer.timeout.connect(self.trigger_glitch)
        self.glitch_timer.start(12000)  # Every 12 seconds

    def trigger_glitch(self):
        if randint(0, 10) > 6:
            self.title_label.start_glitch(600)

    def save_to_textfile(self):


        # Generate password
        password = f"{choice(ascii_uppercase)}{choice(ascii_lowercase)}{choice(digits)}{choice(punctuation)}{choice(ascii_uppercase)}{choice(ascii_lowercase)}{choice(digits)}{choice(punctuation)}"

        # Add some randomness for longer passwords
        for _ in range(4):
            char_pool = ascii_uppercase + ascii_lowercase + digits + punctuation
            password += choice(char_pool)

        # Display with typewriter effect
        self.password_on_window.show()
        self.current_password = password
        self.type_index = 0

        self.type_timer = QTimer()
        self.type_timer.timeout.connect(self.typewriter_effect)
        self.type_timer.start(80)

        # Save to file
        try:
            if self.placeholder.text():
                with open("password_file.txt", "a+") as file:
                    file.write(f"{self.placeholder.text()} : {password}\n")
            else:
                with open("password_file.txt", "a+") as file:
                    file.write(f"Undefined : {password}\n")
        except Exception as e:
            self.status_label.setText(f"Error saving: {str(e)}")

        # Show buttons
        self.copy_to_clipboard.show()
        self.exit_app.show()

    def typewriter_effect(self):
        if self.type_index < len(self.current_password):
            current_text = self.current_password[:self.type_index + 1]
            self.password_on_window.setText(current_text)
            self.type_index += 1
        else:
            self.type_timer.stop()
            # No success message - just quiet completion

    def copy_text(self):
        try:
            copy(self.password_on_window.text())


            # Brief visual feedback
            original_style = self.copy_to_clipboard.styleSheet()
            self.copy_to_clipboard.setStyleSheet("""
                QPushButton {
                    background: #10b981;
                    border: 1px solid #059669;
                    border-radius: 8px;
                    color: white;
                    font-weight: bold;
                    font-size: 14px;
                    padding: 8px 16px;
                }
            """)
            QTimer.singleShot(300, lambda: self.copy_to_clipboard.setStyleSheet(original_style))

        except Exception as e:
            self.status_label.setText(f"Copy failed: {str(e)}")

    def quit(self):
        sys.exit()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Set dark theme
    app.setStyle('Fusion')
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(17, 24, 39))
    palette.setColor(QPalette.WindowText, QColor(243, 244, 246))
    app.setPalette(palette)

    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
