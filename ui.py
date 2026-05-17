from PySide6.QtWidgets import QApplication, QListWidgetItem, QWidget, QVBoxLayout, QListWidget , QMainWindow
import pyperclip
from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtGui import QIcon
import keyboard
import time

class ClipboardWindow(QMainWindow):
    show_signal = Signal()

    def __init__(self, storage):
        super().__init__()

        self.storage = storage

        # Window settings
        self.setWindowTitle("Clipboard")
        self.setWindowIcon( QIcon("img.png"))
        self.resize(350,400) 
        self.setFixedSize(360,380)
        self.setWindowFlags(Qt.WindowCloseButtonHint )

        # List widget
        self.list_widget = QListWidget()

        self.list_widget.itemClicked.connect(self.on_click_item) # onclick 

        self.setCentralWidget(self.list_widget) 

        self.show_signal.connect(self.show_window)

    def refresh_items(self):
        self.list_widget.clear()

        items = self.storage.get_data()

        for item in reversed(items):  # latest first
            temp_list_widget_item = QListWidgetItem(item if len(item) <= 50 else item[:50])
            temp_list_widget_item.setSizeHint(QSize(0,40))
            self.list_widget.addItem(temp_list_widget_item)

    def show_window(self):
        self.refresh_items()
        self.show()
        self.raise_()
        self.activateWindow()

    def on_click_item(self, item):
        text = item.text()
        self.hide()
        pyperclip.copy(text)
        time.sleep(0.1)
        keyboard.send("ctrl+v")
        print("Copied back:", text)