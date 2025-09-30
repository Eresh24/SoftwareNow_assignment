import tkinter as tk

class MenuBar:
    def __init__(self, root):
        self.menubar = tk.Menu(root)
        self.file_menu = tk.Menu(self.menubar, tearoff=0)
        self.file_menu.add_command(label="File", command=self.new_file)