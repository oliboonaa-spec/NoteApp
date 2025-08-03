# settings.py

from tkinter import *
from tkinter import messagebox

class SettingsWindow(Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Settings")
        self.geometry("300x200")
        self.resizable(False, False)

        label = Label(self, text="App Settings", font=("Helvetica", 14, "bold"))
        label.pack(pady=10)

        # Example setting: font size
        font_size_label = Label(self, text="Font Size (Not functional yet):")
        font_size_label.pack(pady=5)

        self.font_entry = Entry(self)
        self.font_entry.pack(pady=5)

        apply_btn = Button(self, text="Apply", command=self.apply_settings)
        apply_btn.pack(pady=10)

    def apply_settings(self):
        size = self.font_entry.get()
        messagebox.showinfo("Settings", f"Font size '{size}' saved (not applied yet).")
