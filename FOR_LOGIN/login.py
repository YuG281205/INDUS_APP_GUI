import sys
import session
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel , QPushButton , QLineEdit
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt

sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\AFTER LOGIN STUDENT")
from layout import MainWindow
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\SQL")
sys.path.append(r"C:\Users\yugjh\PyCharmMiscProject\GUI_PY\AFTER LOGIN TEACHER")

from T_layout import MainWindow2
import pymysql
from RetriveData import checkStudent,checkTeacher
mydb =pymysql.connect(
    host="localhost",
    user="root",
    password="YuG@#2647",
    database="indusapp"
)


class MainWindow1(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Indus University Portal ")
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
        label1.setGeometry(225, 60, 150, 50)
        label1.setPixmap(img)
        label1.setScaledContents(True)

        label2=QLabel("INDUS INSTITUTE OF TECHNOLOGY AND",self)
        label2.setGeometry(135,120,600,20)
        label2.setStyleSheet("color:#4f4f4f;font-weight:400")
        label2.setScaledContents(True)

        label3 = QLabel("ENGINEERING-Ahmedabad", self)
        label3.setGeometry(195, 130, 600, 50)
        label3.setScaledContents(True)
        label3.setStyleSheet("color:#4f4f4f;font-weight:400")

        label4 = QLabel("Welcome Back!",self)
        label4.setGeometry(195,200,600,50)
        label4.setScaledContents(True)
        label4.setStyleSheet("color:#4f4f4f;font-weight:high;font-family-poppins;font-size:28px")


        label5=QLabel("User Name",self)
        label5.setGeometry(20,300,600,50)
        label5.setScaledContents(True)
        label5.setStyleSheet("color:#4f4f4f;font-weight:high;font-family-poppins;font-size:22px")

        self.line1=QLineEdit(self)
        self.line1.setGeometry(20,350,500,50)
        self.line1.setPlaceholderText("Enter your enrollment number",)

        label6 = QLabel("Password", self)
        label6.setGeometry(20, 400, 600, 50)
        label6.setScaledContents(True)
        label6.setStyleSheet("color:#4f4f4f;font-weight:high;font-family-poppins;font-size:22px")

        self.line2 = QLineEdit(self)
        self.line2.setGeometry(20, 450, 500, 50)
        self.line2.setPlaceholderText("Enter your password")

        button1 = QPushButton("Submit",self)
        button1.setGeometry(185,550,200,50)
        button1.setStyleSheet("color:#4f4f4f;font-weight:high;font-family-poppins;font-size:22px")
        button1.clicked.connect(self.submit)

    def submit(self):
        if checkStudent(self.line1.text(),self.line2.text()):
            print("STUDENT ACCESS GIVEN")
            session.current_user = self.line1.text()
            x=MainWindow()
            x.show()
        elif checkTeacher(self.line1.text(),self.line2.text()):
            print("TEACHER ACCESS GIVEN")
            session.current_user = self.line1.text()
            x1=MainWindow2()
            x1.show()
        else:
            print("ACCESS DENIED")


def main():
    app = QApplication(sys.argv)
    window = MainWindow1()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()