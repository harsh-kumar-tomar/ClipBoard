import time

import keyboard
import pyperclip
import random
from datetime import datetime,date

buffer = ""
is_listening = False

def keyboard_listner(callable):
    print("hotkey Listening...")
    keyboard.add_hotkey('ctrl+l',callback=callable)
    keyboard.wait()

def enter_listner():
    print("em , ph Listening...")
    keyboard.on_press(on_key)
    keyboard.wait()



def on_key(event):
    global is_listening,buffer

    key = event.name

    if key == "<":
        is_listening = True
        buffer = "<"
        return

    if is_listening:
        print("listening buffer val: ",buffer)
        if key == "space":
            result = process_buffer(buffer)
            print("final buffer",buffer)
            
            if result:

                if result != -1:
                    for _ in range(len(buffer)+1):
                        keyboard.send("backspace")
                    
                    pyperclip.copy(result)
                    keyboard.send("ctrl+v")

                is_listening = False
                buffer = ""
            else:
                buffer += " "

        elif key == "backspace":
            buffer = buffer[:-1]
        elif len(key) == 1  :
            buffer += key 

def process_buffer(text : str):
    text = text[1:].strip()

    match text:
        case "em": 
            return "harsh@gmail.com"
        case "ph": 
            return "928382828222"
        case "nm":
            return "harsh"
        case "ad":
            return "ibrahimpur, chhapna road , bulandshahr"
        case "d":
            return date.today().strftime("%d-%m-%Y")
        case "dt":
            return datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        case "t":
            return datetime.now().time().strftime("%H:%M:%S")
        case "rand":
            return str(random.randint(1,100))
        case "c":
            keyboard.send("ctrl+v")
            return -1
            

