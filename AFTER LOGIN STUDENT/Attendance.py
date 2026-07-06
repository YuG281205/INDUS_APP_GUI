import sys

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QMainWindow, QPushButton, QVBoxLayout, QHBoxLayout,
    QWidget, QLabel, QScrollArea
)
import session
from PyQt5.QtGui import QFont, QIcon
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\SQL")
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\FOR_LOGIN")
from RetriveCourse import stud_enCourse1, stud_enCourse2
from AttendanceRetrive import attPSC,attCN,totalPSC,totalCN
import matplotlib.pyplot as plt
import numpy as np

def Attend(self):
    button = QPushButton("  Attendance", self)
    button.setGeometry(0, 275, 600, 75)
    button.setIcon(QIcon("../images/attendance.svg"))
    button.setStyleSheet(
        "QPushButton{"
        "border:2px solid #f4b400;"
        "border-radius:15px;"
        "font-weight:200;"
        "font-size:25px;"
        "text-align:left;"
        "padding-left:15px;"
        "font-family:poppins;"
        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
        "stop:0 #f4b400, stop:0.2 #f4b400, stop:0.2 white, stop:1 white);"
        "}"
        "QPushButton:hover{"
        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
        "stop:0 #f4b400, stop:0.8 #f4b400, stop:0.8 white, stop:1 white);"
        "font-size:28px;"
        "padding-left:20px;"
        "border-radius:20px;"
        "text-decoration:underline;"
        "}"
    )

    # Keep reference to window to prevent garbage collection
    self.attendance_window = None

    def click():
        print("Attendance Clicked")
        self.attendance_window = AttendanceWindow()
        self.attendance_window.show()
    button.clicked.connect(click)



class AttendanceWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Attendance Window")
        self.setGeometry(700, 300, 600, 600)
        self.setWindowIcon(QIcon("../images/indus.png"))
        self.initUI()

    def initUI(self):

        label_title = QLabel("<center>ATTENDANCE</center>",self)
        label_title.setFont(QFont("Arial", 10))
        label_title.setStyleSheet(
            "color:white;"
            "border:1px solid white;"
            "font-family:poppins;"
            "font-size:22px;"
            "background-color:#f4b400;"
            "font-weight:500;"
        )
        label_title.setGeometry(0,0,600,70)


        x=stud_enCourse1(session.current_user)
        print(x)
        y=stud_enCourse2(session.current_user)
        print(y)

        preP=attPSC(session.current_user)
        preC=attCN(session.current_user)
        totalP=totalPSC(session.current_user)
        totalC=totalCN(session.current_user)
        if x=="CN":
            l1=QLabel("Computer Networks",self)
            l1_1=QLabel(f"{preC}/{totalC}\n{(preC/totalC)*100}%",self)
        else:
            l1=QLabel("Subject 1",self)
        l1.setGeometry(0,80,490,75)
        l1_1.setGeometry(495,80,95,75)

        if (preC/totalC)*100>70:
            l1.setStyleSheet("padding:15px;"
                         "font-size:20px;"
                         "font-family:CALIBRI;"
                         "border:1px solid black;"
                         "MARGIN-LEFT:2PX;"
                         )
            l1_1.setStyleSheet("padding:15px;"
                         "font-size:18px;"
                         "font-family:CALIBRI;"
                         "border:1px solid black;"
                         "MARGIN-LEFT:2PX;"
                         "color:green;"
                         "FONT-WEIGHT:400;"
                         )
        elif (preC/totalC)*100<70 and (preC/totalC)*100>40:
            l1.setStyleSheet("padding:15px;"
                             "font-size:20px;"
                             "font-family:calibri;"
                             "border:1px solid black;"
                             
                             "MARGIN-LEFT:2PX")
            l1_1.setStyleSheet("padding:15px;"
                               "font-size:18px;"
                               "font-family:Tcalibri;"
                               "border:1px solid black;"
                               
                               "MARGIN-LEFT:2PX;"
                               "color:#f4b400;"
                               )
        else:
            l1.setStyleSheet("padding:15px;"
                             "font-size:20px;"
                             "font-family:calibri;"
                             "border:1px solid black;"
                             
                             "MARGIN-LEFT:2PX")
            l1_1.setStyleSheet("padding:15px;"
                               "font-size:18px;"
                               "font-family:calibri;"
                               "border:1px solid black;"
                               
                               "MARGIN-LEFT:2PX;"
                               "color:red;"
                               )


        if y == "PSC":
            l2 = QLabel("Programming for Scientific Computing ", self)
            l2_1=QLabel(f"{preP}/{totalP}\n{(preP/totalP)*100}%",self)
        else:
            l2 = QLabel("Subject 2", self)
        l2.setGeometry(0, 185, 490, 75)
        l2_1.setGeometry(495, 185, 95, 75)
        if (preP / totalP) * 100 > 70:
            l2.setStyleSheet("padding:15px;"
                             "font-size:20px;"
                             "font-family:calibri;"
                             "border:1px solid black;"
                             
                             "MARGIN-LEFT:2PX;"
                             )
            l2_1.setStyleSheet("padding:15px;"
                               "font-size:18px;"
                               "font-family:calibri;"
                               "border:1px solid black;"
                               
                               "MARGIN-LEFT:2PX;"
                               "color:green;"
                               "FONT-WEIGHT:400;"
                               )
        elif (preP / totalP) * 100 < 70 and (preP / totalP) * 100 > 40:
            l2.setStyleSheet("padding:15px;"
                             "font-size:20px;"
                             "font-family:calibri;"
                             "border:1px solid black;"
                             
                             "MARGIN-LEFT:2PX")
            l2_1.setStyleSheet("padding:15px;"
                               "font-size:18px;"
                               "font-family:calibri;"
                               "border:1px solid black;"
                               
                               "MARGIN-LEFT:2PX;"
                               "color:#f4b400;"
                               )
        else:
            l2.setStyleSheet("padding:15px;"
                             "font-size:20px;"
                             "font-family:calibri;"
                             "border:1px solid black;"
                             
                             "MARGIN-LEFT:2PX")
            l2_1.setStyleSheet("padding:15px;"
                               "font-size:18px;"
                               "font-family:calibri;"
                               "border:1px solid black;"
                               
                               "MARGIN-LEFT:2PX;"
                               "color:red;"
                               )
        graph=QPushButton("📈",self)
        graph.setGeometry(0,500,100,50)
        graph.setStyleSheet("QPushButton{"
                            "margin-left:2px;"
                            "padding:5px;"
                            "border:1px solid black;"
                            "border-radius:5px;"
                            "font-family:calibri;"
                            "Background-color:#d9d0e0;"
                            "font-size:40px;"
                            "cursor:pointer;"
                            "}"
                            "QPushButton:hover{"
                            ""
                            "}")
        # x1=np.array(f"{stud_enCourse1(session.current_user)},{stud_enCourse2(session.current_user)}")
        # y1=np.array(f"{(preC/totalC)*100},{(preP/totalP)*100}")
        # plt.bar(x1,y1,color = "red")
        # plt.show()

