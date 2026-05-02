import tkinter as tk

class Stopwatch:
    def __init__(self, root):
        self.root = root
        self.root.title("Stopwatch")
        self.time = 0
        self.running = False

        self.label = tk.Label(root, text="00:00:00", font=("Helvetica", 50))
        self.label.pack()

        self.start_button = tk.Button(root, text="Start", command=self.start)
        self.start_button.pack(side="left")

        self.stop_button = tk.Button(root, text="Stop", command=self.stop)
        self.stop_button.pack(side="left")

        self.reset_button = tk.Button(root, text="Reset", command=self.reset)
        self.reset_button.pack(side="left")

    def update(self):
        if self.running:
            self.time += 1
            hrs, rem = divmod(self.time, 3600)
            mins, secs = divmod(rem, 60)
            self.label.config(text=f"{hrs:02d}:{mins:02d}:{secs:02d}")
            self.root.after(1000, self.update)

    def start(self):
        if not self.running:
            self.running = True
            self.update()

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.time = 0
        self.label.config(text="00:00:00")

root = tk.Tk()
stopwatch = Stopwatch(root)
root.mainloop()
