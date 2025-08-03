# sidebar.py

from tkinter import *

class SidebarFrame(Frame):
    def __init__(self, parent, notes, load_callback):
        super().__init__(parent, width=250, bg="#f0f0f0")
        self.notes = notes
        self.load_callback = load_callback

        # Title
        label = Label(self, text="Notes", font=("Helvetica", 14, "bold"), bg="#f0f0f0")
        label.pack(pady=10)

        # Listbox
        self.listbox = Listbox(self, width=30, height=25, font=("Helvetica", 11))
        self.listbox.pack(padx=10, pady=5, fill=BOTH, expand=True)
        self.listbox.bind("<<ListboxSelect>>", self.load_callback)

    def add_note_title(self, title):
        self.listbox.insert(END, title)

    def update_note_title(self, index, title):
        self.listbox.delete(index)
        self.listbox.insert(index, title)

    def clear_selection(self):
        self.listbox.selection_clear(0, END)

    def get_selected_index(self):
        selection = self.listbox.curselection()
        return selection[0] if selection else None
