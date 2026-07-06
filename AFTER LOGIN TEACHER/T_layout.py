import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel , QPushButton ,QVBoxLayout ,QScrollArea
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt


from T_My_Course import MyCourse
from T_Attendance import Attend
from Fees import fees
from Assignments import Assignment
from Event import event
from Timetable import TT
from Circulars import circ
from Academia_Drive import drive

class MainWindow2(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Indus University Teacher Portal ")
        self.setGeometry(700,50,600,940)
        self.setWindowIcon(QIcon("../images/indus.png"))
        self.initUI()


    def initUI(self):
        label = QLabel("Academia", self)
        label.setGeometry(0, 0, 600, 50)
        label.setFont(QFont("Arial", 10))
        label.setStyleSheet("color:white;background-color:#c21e2a;font-weight:500;")
        label.setAlignment(Qt.AlignVCenter | Qt.AlignHCenter)

        label1 = QLabel(self)
        img = QPixmap("../images/i2.svg")
        label1.setGeometry(235, 60, 150, 50)
        label1.setPixmap(img)
        label1.setScaledContents(True)

        label2=QLabel("INDUS INSTITUTE OF TECHNOLOGY AND",self)
        label2.setGeometry(140,120,600,20)
        label2.setStyleSheet("color:#4f4f4f;font-weight:400;margin-left:2px;")
        label2.setScaledContents(True)

        label3 = QLabel("ENGINEERING-Ahmedabad", self)
        label3.setGeometry(200, 130, 600, 50)
        label3.setScaledContents(True)
        label3.setStyleSheet("color:#4f4f4f;font-weight:400;margin-left:2px;")



        MyCourse(self)
        Attend(self)
        fees(self)
        Assignment(self)
        event(self)
        TT(self)
        circ(self)
        drive(self)

def main():
    app = QApplication(sys.argv)
    window = MainWindow2()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()