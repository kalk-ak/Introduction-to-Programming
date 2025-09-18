import time
import threading
from pynput import keyboard


# A fun typing script that i made that times how fast you can type until you press "!"
# It was a bet I made with my mom to see who could type the fastest
def typing_contest():
    print("Start typing (input ! to quit)")

    stop = threading.Event()
    typed_text = []

    def on_press(key):
        try:
            if key.char == " ":
                typed_text.append(" ")
            else:
                typed_text.append(key.char)
            # print the current state of the typed_text
            print("".join(typed_text), end="\r", flush=True)

            if key.char == "!":
                stop.set()
                return False
        except AttributeError:
            pass

    start = time.time()
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    stop.wait()
    end = time.time()

    duration = end - start
    print(f"Your total time is {duration:.2f}")


typing_contest()
