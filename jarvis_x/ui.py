from __future__ import annotations

import sys

from .brain import JarvisBrain


def main():
    try:
        from PySide6.QtWidgets import QApplication, QMainWindow, QTextEdit, QLineEdit, QPushButton, QVBoxLayout, QWidget
    except ImportError:
        raise SystemExit("PySide6 is not installed. Run: pip install -e '.[ui]'")

    brain = JarvisBrain()
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("Wajahat Ali's Personal AI Assistant — JARVIS X")
    window.resize(900, 650)
    output = QTextEdit(); output.setReadOnly(True)
    entry = QLineEdit(); entry.setPlaceholderText("Ask JARVIS X...")
    send = QPushButton("Send")
    def submit():
        text = entry.text().strip()
        if text:
            output.append(f"<b>You:</b> {text}")
            output.append(f"<b>JARVIS:</b> {brain.handle(text).replace(chr(10), '<br>')}")
            entry.clear()
    send.clicked.connect(submit)
    entry.returnPressed.connect(submit)
    layout = QVBoxLayout(); layout.addWidget(output); layout.addWidget(entry); layout.addWidget(send)
    root = QWidget(); root.setLayout(layout); window.setCentralWidget(root)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
