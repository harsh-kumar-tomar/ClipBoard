# import pyperclip
from PySide6.QtWidgets import *
from PySide6.QtGui import *
from PySide6.QtCore import *
import sys

# pyperclip.copy("hedfei")

# a = pyperclip.paste()
# print(a)


app = QApplication()

window = QMainWindow()
list_widget = QListWidget()

list_widget_item = QListWidgetItem("Some Item")
list_widget_item.setSizeHint(QSize(0,40))


list_widget.addItem(list_widget_item)
list_widget.addItem("1i")
list_widget.addItem("2i")
list_widget.addItem("3i")
list_widget.addItem("4i")
list_widget.addItem("5i")
list_widget.addItem("6i")
list_widget.addItem("7i")
list_widget.addItem("8i")
list_widget.addItem("9i")
list_widget.addItem("10i")
list_widget.addItem("11i")
list_widget.addItem("12i")
list_widget.addItem("13i")
list_widget.addItem("14i")
list_widget.addItem("15i")
list_widget.addItem("16i")
list_widget.addItem("17i")


window.setCentralWidget(list_widget)
window.setWindowTitle("Clipboard")
window.setWindowIcon( QIcon("img.png"))
window.resize(350,400) 
window.setFixedSize(360,380)

window.setWindowFlags(Qt.WindowCloseButtonHint)

window.show()
app.exec()