# to build
# pyinstaller --onefile --noconsole main.py
# pyinstaller --onefile main.py
# pyinstaller --onefile --noconsole --add-data "img.png;." main.py

# 1. clip board listener . 
# we will listener to what is copied , and save it . for now we will use ram
# later we will save it in sqlite db .
# 2. use CTR + L cammond to show GUI of clipboard . 

import clipboard_listener
import hotkey_listener
from storage import Storage
import threading
from utilities import *
from ui import ClipboardWindow
from PySide6.QtWidgets import QApplication

s = Storage()



app = QApplication([])
window = ClipboardWindow(s)

t1 = threading.Thread(target=clipboard_listener.clipboard_listener, args=(s.add, 1))
t2 = threading.Thread(target=hotkey_listener.keyboard_listner , args=(window.show_signal.emit,))
t3 = threading.Thread(target=hotkey_listener.enter_listner )

t1.start()
t2.start()
t3.start()
app.exec()











