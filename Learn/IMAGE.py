import sys
from PyQt5.QtWidgets import QMainWindow , QApplication , QLabel
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Indus University Portal")
        self.setWindowIcon(QIcon("../images/indus.png"))
        self.setGeometry(700,300,600,600)
        label = QLabel("Academia",self)
        label.setGeometry(0,0,600,50)
        label.setFont(QFont("Arial",10))
        label.setStyleSheet("color:white;background-color:#c21e2a;font-weight:500")
        label.setAlignment(Qt.AlignHCenter|Qt.AlignVCenter)
        img=QPixmap("../images/indus1.png")
        label1 = QLabel(self)
        label1.setGeometry(0,50,200,80)
        label1.setPixmap(img)
        label1.setScaledContents(True)

def main():
    app=QApplication(sys.argv)
    window=MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()