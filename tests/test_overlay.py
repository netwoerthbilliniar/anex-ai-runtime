import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLabel
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor, QFont

class OverlayWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Remove window frame
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        # Transparent background
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Mouse clicks pass through
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        # Fullscreen overlay
        self.showFullScreen()

        self.text_x = 100
        self.direction = 5

        # Update loop
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_animation)
        self.timer.start(16)  # ~60 FPS

    def update_animation(self):

        self.text_x += self.direction

        if self.text_x > 1200 or self.text_x < 100:
            self.direction *= -1

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)

        # Semi-transparent green text
        painter.setPen(QColor(0, 255, 120))

        font = QFont()
        font.setPointSize(28)
        font.setBold(True)

        painter.setFont(font)

        painter.drawText(
            self.text_x,
            200,
            "AR Spatial Interface Active"
        )

        painter.end()

def main():

    app = QApplication(sys.argv)

    overlay = OverlayWindow()
    overlay.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()