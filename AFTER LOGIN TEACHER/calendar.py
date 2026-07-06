import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QCalendarWidget, QLabel

class CalendarApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calendar Example")
        self.setGeometry(100, 100, 400, 300)

        layout = QVBoxLayout()

        # Create the calendar widget
        self.calendar = QCalendarWidget(self)
        self.calendar.setGridVisible(True)  # Show grid lines

        # Connect the clicked signal to a function
        self.calendar.clicked.connect(self.date_selected)

        # Label to display selected date
        self.label = QLabel("Selected Date: None", self)

        layout.addWidget(self.calendar)
        layout.addWidget(self.label)
        self.setLayout(layout)

    def date_selected(self, date):
        # `date` is a QDate object
        selected_date = date.toString("yyyy-MM-dd")
        self.label.setText(f"Selected Date: {selected_date}")

        # Print to console
        print("Selected Date:", selected_date)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalendarApp()
    window.show()
    sys.exit(app.exec_())
