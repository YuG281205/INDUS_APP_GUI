import sys
from PyQt5.QtWidgets import  QApplication,QMainWindow,QPushButton
from PyQt5.QtGui import QFont,QIcon

# class MainWindow(QMainWindow):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Attendance")
#         self.setGeometry(700,100,600,800)
#         self.setWindowIcon(QIcon("images/indus.png"))
#         self.circ()

def circ(self):
    button = QPushButton("  Circulars",self)
    button.setGeometry(0,750,600,75)
    button.setIcon(QIcon("../images/circ.svg"))
    button.setStyleSheet(
            "QPushButton{"
            "border:2px solid #40c4ff;"
            "border-radius:15px;"
            "font-weight:400;"
            "font-size:25px;"
            "text-align:left;"
            "padding-left:15px;"
            "font-family:calibri;"
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
            "stop:0 #40c4ff, stop:0.2 #40c4ff, stop:0.2 white, stop:1 white);"
            "margin-left:5px;"
            "margin-right:5px;"
            "}"
            "QPushButton:hover{"
            "background: qlineargradient(x1:0, y1:0, x2:1, y2:0,"
            "stop:0 #40c4ff, stop:0.8 #40c4ff, stop:0.8 white, stop:1 white);"
            "font-size:28px;"
            "padding-left:20px;"
            "border-radius:20px;"
            "text-decoration:underline;"
            "}"
        )
    def click():
        print("Circular Clicked")

    button.clicked.connect(click)


# def main():
#     app=QApplication(sys.argv)
#     window=MainWindow()
#     window.show()
#     sys.exit(app.exec_())

# if __name__=="__main__":
#     main()