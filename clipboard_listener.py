import pyperclip
import time
from typing import *

def clipboard_listener(callback , duration):

    print("Listening...")

    last_value = None

    while True:
        time.sleep(duration)
        latest_value = pyperclip.paste()

        if latest_value != last_value:
            last_value = latest_value
            callback(latest_value)


        





