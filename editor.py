# editor.py

from tkinter import *

class EditorFrame(Frame):
    def __init__(self, parent):
        super().__init__(parent)

        # Title Label
        title_label = Label(self, text="Title:", font=("Helvetica", 12, "bold"))
        title_label.pack(anchor="w", pady=(0, 2))

        # Title Entry
        self.title_entry = Entry(self, width=80, font=("Helvetica", 12))
        self.title_entry.pack(pady=5)

        # Content Label
        content_label = Label(self, text="Content:", font=("Helvetica", 12, "bold"))
        content_label.pack(anchor="w", pady=(10, 2))

        # Text Area
        self.text_area = Text(self, height=20, width=80, font=("Helvetica", 12))
        self.text_area.pack(pady=5)

    def get_title(self):
        return self.title_entry.get().strip()

    def get_content(self):
        return self.text_area.get("1.0", "end-1c").strip()

    def set_title(self, title):
        self.title_entry.delete(0, END)
        self.title_entry.insert(0, title)

    def set_content(self, content):
        self.text_area.delete("1.0", END)
        self.text_area.insert("1.0", content)

    def clear(self):
        self.set_title("")
        self.set_content("")
