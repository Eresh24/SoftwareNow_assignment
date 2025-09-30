import tkinter as tk

class AppWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Tkinter AI HUI")
        self.root.geometry("400x300")
        self.label = tk.Label(self.root, text="Hello, World!")
        self.label.pack(pady=20)
        self.button = tk.Button(self.root, text="Click Me", command=self.on_button_click)
        self.button.pack(pady=10)

    def on_button_click(self):
        self.label.config(text="Button Clicked!")

    def main_loop(self):
        self.root.mainloop()