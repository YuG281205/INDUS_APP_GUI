import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel , QPushButton ,QVBoxLayout,QLineEdit,QCalendarWidget
from PyQt5.QtGui import QIcon,QFont,QPixmap,QTextCharFormat, QBrush, QColor
from PyQt5.QtCore import Qt
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\FOR_LOGIN")
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\SQL")
import session
from RetriveCourse import retriveCourse,t_retriveBranch,t_retriveCourse
from FacultyRetrive import t_nameRetrive
from insert_LDATE import lec_date
def MyCourse(self):
    button = QPushButton(" Courses", self)
    button.setGeometry(0,180,600,75)
    img1=QIcon("../images/open-book.svg")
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
                        "margin-left:5px;"
                        "margin-right:5px;"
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
            self.setGeometry(700, 50, 600, 950)
            self.setWindowIcon(QIcon("../images/indus.png"))
            self.initUI()

        def initUI(self):
            data=t_retriveBranch(session.current_user)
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
            data1=t_nameRetrive(session.current_user)
            print(data1)

            label1 = QLabel(f"Welcome, <b>{data1}</b>", self)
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
                                background-color: GRAY;
                                border-color:black;
                            }
                        """)

            label1.setScaledContents(True)
            label2 = QLabel(f"<b>COURSES📃</b>", self)
            label2.setGeometry(0, 200, 600, 40)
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
                                            background-color: GRAY;
                                            border-color:black;
                                        }
                                    """)

            label2.setScaledContents(True)

            data2 = t_retriveCourse(session.current_user)
            print(data2)
            label3 = QLabel(f"{data2}",self)
            label3.setGeometry(0, 260, 600, 40)
            label3.setFont(QFont("Arial", 10))
            label3.setStyleSheet("""
                            QLabel {
                                color: black;
                                border: 1px solid #c21e2a;
                                font-family: Poppins;
                                font-size: 18px;
                                padding: 5px;
                            }
                            QLabel:hover {
                                background-color: GRAY;
                                border-color:black;
                            }
                        """)

            label3.setScaledContents(True)

            button = QPushButton("Add Lecture 👆🏻",self)
            button.setGeometry(0, 320, 200, 75)
            button.setStyleSheet("QPushButton"
                                 "{"
                                 "Color: black;"
                                "border: 1px solid #c21e2a;"
                                "font-family: Poppins;"
                                "font-size: 18px;"
                                "padding: 5px;"
                                 "border-radius:15px;"
                                 "margin-left:5px;"
                                 "}"
                                "QPushButton:hover"
                                "{"
                                "background-color: GRAY;"
                                "border-color:black;"
                                "}"
                                )
            button.clicked.connect(self.on_add)
        def on_add(self):
            print("clicked")
            self.calendar = QCalendarWidget(self)
            self.calendar.setGeometry(50, 420, 500, 300)  # below the button
            self.calendar.show()
            self.calendar.selectionChanged.connect(self.get_date)
        def get_date(self):
            fmt = QTextCharFormat()
            fmt.setBackground(QBrush(QColor("green")))
            selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
            selected_date1 = self.calendar.selectedDate()
            self.calendar.setDateTextFormat(selected_date1,fmt)
            lec_date(session.current_user,selected_date)
            print(selected_date)

    def on_click():
        print("MY COURSE CLICKED")
        self.x = CourseWindow()
        self.x.show()
    button.clicked.connect(on_click)





