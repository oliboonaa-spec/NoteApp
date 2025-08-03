from tkinter import *
from tkinter import messagebox, simpledialog

# Dummy SidebarFrame and EditorFrame (replace with your real imports)
class SidebarFrame(Frame):
    def __init__(self, master, notes, on_select, **kwargs):
        super().__init__(master, **kwargs)
        self.listbox = Listbox(self, width=30)
        self.listbox.pack(fill=BOTH, expand=True)
        self.listbox.bind("<<ListboxSelect>>", lambda e: on_select())

    def add_note_title(self, title):
        self.listbox.insert(END, title)

    def get_selected_index(self):
        sel = self.listbox.curselection()
        return sel[0] if sel else None

    def update_note_title(self, index, title):
        self.listbox.delete(index)
        self.listbox.insert(index, title)

    def clear_selection(self):
        self.listbox.selection_clear(0, END)

class EditorFrame(Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.title_entry = Entry(self, font=("Arial", 14))
        self.title_entry.pack(fill=X, pady=5)
        self.text = Text(self, height=15)
        self.text.pack(fill=BOTH, expand=True)

    def get_title(self):
        return self.title_entry.get()

    def get_content(self):
        return self.text.get("1.0", END).strip()

    def set_title(self, title):
        self.title_entry.delete(0, END)
        self.title_entry.insert(0, title)

    def set_content(self, content):
        self.text.delete("1.0", END)
        self.text.insert("1.0", content)

    def clear(self):
        self.set_title("")
        self.set_content("")

# Simple Note class for demo
class Note:
    def __init__(self, title, content):
        self.title = title
        self.content = content
    def to_dict(self):
        return {"title": self.title, "content": self.content}

# Simple "database"
notes = []

# Login function: modal dialog that returns True if login succeeds
def login_popup(root):
    login_win = Toplevel(root)
    login_win.title("Login")
    login_win.geometry("300x150")
    login_win.grab_set()  # make modal

    Label(login_win, text="Username:").pack(pady=(15,5))
    username_entry = Entry(login_win)
    username_entry.pack(pady=5)

    Label(login_win, text="Password:").pack(pady=5)
    password_entry = Entry(login_win, show="*")
    password_entry.pack(pady=5)

    result = {"success": False}

    def try_login():
        u = username_entry.get().strip()
        p = password_entry.get().strip()
        if u and p:
            result["success"] = True
            login_win.destroy()
        else:
            messagebox.showerror("Login failed", "Please enter username and password")

    Button(login_win, text="Login", command=try_login).pack(pady=10)
    root.wait_window(login_win)
    return result["success"]

def main():
    root = Tk()
    root.withdraw()  # hide main window

    if not login_popup(root):
        root.destroy()
        return

    root.deiconify()
    root.title("NotesAI")
    root.geometry("900x600")
    root.config(bg="#f0f2f5")

    # Setup Sidebar and Editor
    def on_note_select():
        index = sidebar.get_selected_index()
        if index is not None and index < len(notes):
            note = notes[index]
            editor.set_title(note.title)
            editor.set_content(note.content)

    sidebar = SidebarFrame(root, notes, on_note_select, bg="#ddd")
    sidebar.pack(side=LEFT, fill=Y, padx=10, pady=10)

    main_frame = Frame(root, bg="#fff")
    main_frame.pack(side=RIGHT, fill=BOTH, expand=True, padx=10, pady=10)

    title_label = Label(main_frame, text="Welcome to NotesAI", font=("Arial", 20), bg="#fff")
    title_label.pack(pady=10)

    editor = EditorFrame(main_frame, bg="#eee")
    editor.pack(fill=BOTH, expand=True, padx=10, pady=10)

    button_frame = Frame(main_frame, bg="#fff")
    button_frame.pack(pady=10)

    def add_note():
        title = editor.get_title().strip()
        content = editor.get_content()

        if not title:
            messagebox.showwarning("Missing Title", "Please enter a note title.")
            return
        if not content:
            messagebox.showwarning("Empty Note", "Please write something in the note.")
            return

        selected = sidebar.get_selected_index()
        if selected is not None and selected < len(notes):
            notes[selected] = Note(title, content)
            sidebar.update_note_title(selected, title)
        else:
            note = Note(title, content)
            notes.append(note)
            sidebar.add_note_title(title)

        editor.clear()
        sidebar.clear_selection()
        messagebox.showinfo("Success", "Note saved successfully.")

    def new_note():
        editor.clear()
        sidebar.clear_selection()

    Button(button_frame, text="Add / Update", bg="#27ae60", fg="white", command=add_note, width=15).pack(side=LEFT, padx=5)
    Button(button_frame, text="New", bg="#2980b9", fg="white", command=new_note, width=15).pack(side=LEFT, padx=5)

    root.mainloop()

if __name__ == "__main__":
    main()
