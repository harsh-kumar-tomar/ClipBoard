import threading

def create_thread(func,):
    t = threading.Thread(target=func,daemon=True)
    t.start()
    return t