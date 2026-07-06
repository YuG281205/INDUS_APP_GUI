import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel , QPushButton ,QVBoxLayout
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt

sys.path.append(r'C:\Users\yugjh\PyCharmMiscProject\GUI_PY\SQL')
sys.path.append(r'C:\Users\yugjh\PyCharmMiscProject\GUI_PY\FOR_LOGIN')
import session
from RetriveCourse import retriveCourse
from FacultyRetrive import facultyRetrive1,facultyRetrive2
def MyCourse(self):
    button = QPushButton(" My Courses", self)
    button.setGeometry(0,180,600,75)
    img1=QIcon("../images/open-book.svg")
    button.setIcon(img1)
    button.setStyleSheet(
                        "QPushButton{"
                        "border:2px solid #c21e2a;"
                        "border-radius:15px;"
                        "font-weight:200;"
                        "font-size:25px;"
                        "text-align:left;"
                        "padding-left:15px;"
                        "font-family:poppins;"
                        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
                        "stop:0 #c21e2a, stop:0.2 #c21e2a, stop:0.2 white, stop:1 white);"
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
    class CourseWindow(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("My Course Window")
            self.setGeometry(700, 300, 600, 600)
            self.setWindowIcon(QIcon("../images/indus.png"))
            self.initUI()

        def initUI(self):
            data=retriveCourse(session.current_user)
            print(data)
            label = QLabel(data,self)
            label.setGeometry(0, 0, 600, 80)
            label.setFont(QFont("Arial", 10))
            label.setStyleSheet("color:white;"
                                "border:1px solid white;"
                                "text-align:center;"
                                "align-content:center;"
                                "align-items:center;"
                                "font-family:poppins;"
                                "font-size:22px;"
                                "background-color:#c21e2a;"
                                "padding-left:160px;"
                                "font-weight:500;")
            label.setScaledContents(True)
            data1=facultyRetrive1(session.current_user)
            print(data1)
            label1 = QLabel(f"Programming for Scientific Computing 🐍"
                            f"\nPSC FACULTY(CE0001):{str(data1)}"
                            f"\nCredit:4",self)
            label1.setGeometry(0, 100, 600, 80)
            label1.setFont(QFont("Arial", 10))
            label1.setStyleSheet("""
                QLabel {
                    color: black;
                    border: 1px solid #c21e2a;
                    font-family: Poppins;
                    font-size: 18px;
                    padding: 5px;
                }
                QLabel:hover {
                    background-color: lightgreen;
                    border-color:black;
                }
            """)

            label1.setScaledContents(True)

            data2 = facultyRetrive2(session.current_user)
            print(data2)
            label2 = QLabel(f"Computer Networks 🛜"
                            f"\nCN FACULTY(CE0002):{str(data2)}"
                            f"\nCredit:4", self)
            label2.setGeometry(0, 200, 600, 80)
            label2.setFont(QFont("Arial", 10))
            label2.setStyleSheet("""
                            QLabel {
                                color: black;
                                border: 1px solid #c21e2a;
                                font-family: Poppins;
                                font-size: 18px;
                                padding: 5px;
                            }
                            QLabel:hover {
                                background-color: lightblue;
                                border-color:black;
                            }
                        """)
            label2.setScaledContents(True)

    def on_click():
        print("MY COURSE CLICKED")
        self.x=CourseWindow()
        self.x.show()



    button.clicked.connect(on_click)





