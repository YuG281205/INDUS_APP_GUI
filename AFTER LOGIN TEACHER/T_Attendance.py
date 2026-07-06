import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QLabel,
    QCalendarWidget, QWidget, QVBoxLayout, QHBoxLayout,
    QRadioButton, QScrollArea,QButtonGroup
)
from PyQt5.QtGui import QFont, QIcon
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\SQL")
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\FOR_LOGIN")
import session
from RetriveStudent import retrive_sid,retrive_sname
from Retrive_LDate import retriveDate
from RetriveCourse import tt_retriveCourse
from functools import partial
from FillAttendance import fillAttendance,updateAttendance

def Attend(self):
    button = QPushButton("  Attendance", self)
    button.setGeometry(0, 275, 600, 75)
    button.setIcon(QIcon("../images/attendance.svg"))
    button.setStyleSheet(
        "QPushButton{"
        "border:2px solid #f4b400;"
        "border-radius:15px;"
        "font-weight:400;"
        "font-size:25px;"
        "text-align:left;"
        "padding-left:15px;"
        "font-family:calibri;"
        "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
        "stop:0 #f4b400, stop:0.2 #f4b400, stop:0.2 white, stop:1 white);"
        "margin-left:5px;"
        "margin-right:5px;"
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

    class AttendanceWindow(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("Attendance Window")
            self.setGeometry(700, 50, 600, 950)
            self.setWindowIcon(QIcon("../images/indus.png"))
            self.selected_date = None
            self.initUI()
            y = tt_retriveCourse(session.current_user)
            print(y)

        def initUI(self):
            # Title
            self.label_title = QLabel("<center>ATTENDANCE</center>", self)
            self.label_title.setFont(QFont("Arial", 10))
            self.label_title.setGeometry(0, 0, 600, 80)
            self.label_title.setStyleSheet(
                "color:white;"
                "border:1px solid white;"
                "font-family:poppins;"
                "font-size:22px;"
                "background-color:#f4b400;"
                "font-weight:500;"
            )

            # Calendar
            self.calendar = QCalendarWidget(self)
            self.calendar.setGridVisible(True)
            self.calendar.setGeometry(100, 100, 400, 300)
            self.calendar.clicked.connect(self.date_selected)

            # Selected Date label
            self.label1 = QLabel("Selected Date: None", self)
            self.label1.setGeometry(100, 420, 300, 40)
            self.label1.setFont(QFont("Arial", 8))

            # Scrollable section (below calendar & label)
            self.scroll_area = QScrollArea(self)
            self.scroll_area.setGeometry(50, 480, 500, 400)  # position of scroll area
            self.scroll_area.setWidgetResizable(True)

            self.container = QWidget()
            self.vbox = QVBoxLayout(self.container)



        def date_selected(self, date):
            self.selected_date = date.toString("yyyy-MM-dd")
            self.label1.setText(f"Selected Date: {self.selected_date}")
            print("Selected Date:", self.selected_date)

            def clear_layout(layout):
                if layout is not None:
                    while layout.count():
                        child = layout.takeAt(0)
                        if child.widget():
                            child.widget().deleteLater()
                        elif child.layout():
                            clear_layout(child.layout())

            clear_layout(self.vbox)
            self.scroll_area.takeWidget()
            self.container = QWidget()
            self.vbox = QVBoxLayout(self.container)
            self.scroll_area.setWidget(self.container)
            l1 = []
            self.y = tt_retriveCourse(session.current_user)
            print(self.y)
            for x in retriveDate(session.current_user):
                l1.append(x)
            if l1.count(self.selected_date) > 0:
                for i, j in zip(retrive_sid(session.current_user), retrive_sname(session.current_user)):
                    row = QHBoxLayout()
                    self.lbl = QLabel(f"{i}    {j.upper()}")
                    group = QButtonGroup(self)
                    self.rb = QRadioButton("Present")
                    self.rb.setStyleSheet("color:green;"
                                          "border:1px solid green;"
                                          "border-radius:5px;"
                                          "padding:10px;")
                    group.addButton(self.rb)
                    self.rb1 = QRadioButton("Not Present")
                    self.rb1.setStyleSheet("color:RED;"
                                           "border:1px solid red;"
                                          "border-radius:5px;"
                                           "padding:10px;")
                    group.addButton(self.rb1)
                    row.addWidget(self.lbl)
                    row.addWidget(self.rb)
                    row.addWidget(self.rb1)
                    self.vbox.addLayout(row)
                    self.rb.toggled.connect(partial(self.change, i,1,self.selected_date,self.y))
                    self.rb1.toggled.connect(partial(self.change, i,0,self.selected_date,self.y))

                self.scroll_area.setWidget(self.container)

            else:
                lab = QLabel("NO LECTURE TODAY")
                lab.setFont(QFont("Arial", 12))
                self.vbox.addWidget(lab)
                self.scroll_area.setWidget(self.container)

        def change(self, sid,  val , date ,course):
            radio_button = self.sender()
            if radio_button.isChecked():
                print(f"Student {sid} is {radio_button.text()}")
                if radio_button.text()=="Present":
                    radio_button.setStyleSheet("background-color:green;"
                                               "color:black;"
                                               "border:1px solid green;"
                                               "border-radius:5px;"
                                               "padding:10px;")


                else:
                    radio_button.setStyleSheet("background-color:red;"
                                               "color:black;"
                                               "border:1px solid red;"
                                               "border-radius:5px;"
                                               "padding:10px;")
            if not radio_button.isChecked():
                    print(f"Student {sid} is {radio_button.text()}")
                    if radio_button.text() == "Present":
                        radio_button.setStyleSheet("background-color:white;"
                                                   "color:green;"
                                                   "border:1px solid green;"
                                                   "border-radius:5px;"
                                                   "padding:10px;")


                    else:
                        radio_button.setStyleSheet("background-color:white;"
                                                   "color:red;"
                                                   "border:1px solid red;"
                                                   "border-radius:5px;"
                                                   "padding:10px;")
            updateAttendance(sid,val,date,course)


    def click():
        print("Attendance Clicked")
        self.attendance_window = AttendanceWindow()
        self.attendance_window.show()

    button.clicked.connect(click)
