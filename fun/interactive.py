import tkinter as tk
import time

class TypingContestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Contest")
        self.start = 0
        self.end = 0

        # Create the text area
        self.text_area = tk.Text(root, height=10, width=50)
        self.text_area.pack()

        # Create the start button
        self.start_button = tk.Button(root, text="Start", command=self.start_contest)
        self.start_button.pack()

        # Create the status label
        self.status_label = tk.Label(root, text="Press 'Start' to begin.")
        self.status_label.pack()

        self.text_area.bind("<KeyRelease>", self.on_key_release)
        self.contest_running = False

    def start_contest(self):
        self.contest_running = True
        self.start = time.time()
        self.text_area.delete(1.0, tk.END)
        self.text_area.config(state=tk.NORMAL)
        self.status_label.config(text="Typing contest started. Type '!' to end.")
        self.text_area.focus_set()

    def on_key_release(self, event):
        if self.contest_running and '!' in self.text_area.get(1.0, tk.END):
            self.contest_running = False
            self.end = time.time()
            self.text_area.config(state=tk.DISABLED)
            self.status_label.config(text=f"Contest ended. You typed: {self.text_area.get(1.0, tk.END).strip()}\n your total is {self.end - self.start}")

if __name__ == "__main__":
    root = tk.Tk()
    app = TypingContestApp(root)
    root.mainloop