from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QGraphicsDropShadowEffect
from PyQt5.QtGui import QMovie, QFont, QColor
from PyQt5.QtCore import Qt, QTimer, QSize, pyqtSignal, QObject
import threading
import subprocess
import os
import sys
from jarvis import main

class SizeAnimator(QObject):
    sizeChanged = pyqtSignal(QSize)

    def animate(self, size, delay=0):
        QTimer.singleShot(delay, lambda: self.sizeChanged.emit(size))

class JarvisUI(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Jarvis - Voice Assistant')
        self.setGeometry(100, 100, 600, 700)

        # Set window attributes for transparency
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlag(Qt.FramelessWindowHint)
        self.setStyleSheet("QWidget { background-color: transparent; }")

        # Main layout - vertical
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 40, 20, 40)
        main_layout.setSpacing(30)

        # GIF Label (animated thinking indicator)
        self.mic_label = QLabel(self)
        self.mic_label.setAlignment(Qt.AlignCenter)
        self.mic_label.setCursor(Qt.PointingHandCursor)
        self.mic_label.mousePressEvent = self.start_listening
        self.add_gif_to_label(self.mic_label,
                              "cbe227_fb70e39e9dd94e30bbe30c48b2367dd8~mv2.gif",
                              size=(400, 250))

        # Status label (shows what Jarvis is doing)
        self.status_label = QLabel("Click to Speak")
        self.status_label.setAlignment(Qt.AlignCenter)
        status_font = QFont("Arial", 16, QFont.Bold)
        self.status_label.setFont(status_font)
        self.status_label.setStyleSheet("""
            QLabel {
                color: #00BFFF;
                background-color: rgba(0, 0, 0, 150);
                padding: 12px;
                border-radius: 8px;
                border: 2px solid #00BFFF;
            }
        """)

        # Instructions label
        self.info_label = QLabel("🎤 Click the GIF or press Spacebar to activate")
        self.info_label.setAlignment(Qt.AlignCenter)
        info_font = QFont("Arial", 11)
        self.info_label.setFont(info_font)
        self.info_label.setStyleSheet("color: #CCCCCC;")

        # Add widgets to layout
        main_layout.addStretch()
        main_layout.addWidget(self.mic_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.status_label, alignment=Qt.AlignCenter)
        main_layout.addWidget(self.info_label, alignment=Qt.AlignCenter)
        main_layout.addStretch()

        # Initialize variables
        self.process = None
        self.is_listening = False
        self.size_animator = SizeAnimator()
        self.size_animator.sizeChanged.connect(self.mic_label.setFixedSize)
        
        # Keypress handler for spacebar
        self.setFocusPolicy(Qt.StrongFocus)

    def add_gif_to_label(self, label, gif_path, size=None, alignment=None):
        """Load and display GIF with transparent background and shadow effect"""
        if not os.path.exists(gif_path):
            label.setText(f"GIF not found:\n{gif_path}")
            label.setStyleSheet("color: red; background: rgba(0,0,0,100);")
            return

        movie = QMovie(gif_path)
        label.setMovie(movie)
        self.movie = movie  # Keep reference
        movie.start()

        if size:
            label.setFixedSize(*size)

        if alignment:
            label.setAlignment(alignment)

        # Transparent background for label
        label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
            }
        """)

        # Add elegant drop shadow effect
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 191, 255, 180))  # Blue glow
        shadow.setOffset(0, 0)
        label.setGraphicsEffect(shadow)

    def start_listening(self, event):
        """Start listening when GIF is clicked"""
        if not self.is_listening:
            self.is_listening = True
            self.update_status("🎤 Listening...", "#00FF00")
            subprocess_thread = threading.Thread(target=self.run_main_file)
            subprocess_thread.daemon = True
            subprocess_thread.start()

    def keyPressEvent(self, event):
        """Handle spacebar press to start listening"""
        if event.key() == Qt.Key_Space and not self.is_listening:
            self.start_listening(None)
        elif event.key() == Qt.Key_Escape:
            self.close()

    def run_main_file(self):
        """Run the main Jarvis file in a thread"""
        try:
            # Update status to thinking
            self.update_status("🧠 Jarvis Thinking...", "#FFA500")
            
            # Get the current directory
            current_directory = os.path.dirname(os.path.abspath(__file__))

            # Run jarvis.py directly instead of hardcoded path
            command = ["python", "jarvis.py"]
            self.process = subprocess.Popen(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                cwd=current_directory
            )

            # Wait for process to complete
            output, error = self.process.communicate()
            
            # Process complete
            if self.process.returncode == 0:
                self.update_status("✓ Done! Click to Speak Again", "#00FF00")
            else:
                self.update_status("⚠ Ready to Listen", "#FF6B6B")

            # Reset after 2 seconds
            QTimer.singleShot(2000, self.reset_ui)

        except Exception as e:
            self.update_status(f"✗ Error: {str(e)}", "#FF6B6B")
            QTimer.singleShot(2000, self.reset_ui)
            print(f"Error running Jarvis: {str(e)}")

    def update_status(self, message, color):
        """Update the status label with message and color"""
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f"""
            QLabel {{
                color: {color};
                background-color: rgba(0, 0, 0, 150);
                padding: 12px;
                border-radius: 8px;
                border: 2px solid {color};
            }}
        """)

    def reset_ui(self):
        """Reset UI to initial state"""
        self.is_listening = False
        self.update_status("Click to Speak", "#00BFFF")
        self.size_animator.animate(QSize(400, 250))

def UI():
    """Launch the Jarvis UI"""
    app = QApplication([])
    
    jarvis_ui = JarvisUI()
    jarvis_ui.showFullScreen()

    sys.exit(app.exec_())

t1 = threading.Thread(target=main)
t2 = threading.Thread(target=UI)
t1.start()
t2.start()
t1.join()
t2.join()