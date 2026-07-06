import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel , QPushButton ,QVBoxLayout
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt
def Assignment(self):
    button = QPushButton(" Assignments", self)
    button.setGeometry(0,465,600,75)
    img1=QIcon("../images/assign.svg")
    button.setIcon(img1)
    button.setStyleSheet(
                        "QPushButton{"
                        "border:2px solid #c21e2a;"
                        "border-radius:15px;"
                        "font-weight:400;"
                        "font-size:25px;"
                        "text-align:left;"
                        "padding-left:15px;"
                        "font-family:calibri;"
                        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
                        "stop:0 #c21e2a, stop:0.2 #c21e2a, stop:0.2 white, stop:1 white);"
                        "margin-right:5px;"
                        "margin-left:5px;"
                        "}"
                        "QPushButton:hover{"
                        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
                        "stop:0 #c21e2a, stop:0.8 #c21e2a, stop:0.8 white, stop:1 white);"
                        "font-size:28px;"
                        "padding-left:20px;"
                        "border-radius:20px;"
                        "text-decoration:underline"
                       "}"
                    )

    def on_click():
        print("ASSSIGNMENT CLICKED")

    button.clicked.connect(on_click)





