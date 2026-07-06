import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QScrollArea

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Scroll Bar Example")
window.setGeometry(100, 100, 300, 200)

# Scroll Area
scroll = QScrollArea(window)
scroll.setGeometry(20, 20, 260, 160)

# Content for scroll
content = QWidget()
layout = QVBoxLayout(content)

# Add many labels to force scrolling
for i in range(1, 21):
    layout.addWidget(QLabel(f"Label {i}"))

scroll.setWidget(content)

window.show()
sys.exit(app.exec_())
