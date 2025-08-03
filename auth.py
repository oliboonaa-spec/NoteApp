from tkinter import *

class AuthWindow:
    def __init__(self, master):
        self.top = Toplevel(master)
        self.top.title("Login")
        self.top.geometry("300x200")
        self.top.grab_set()

        Label(self.top, text="Username:").pack(pady=(20, 5))
        self.username_entry = Entry(self.top)
        self.username_entry.pack(pady=5)

        Label(self.top, text="Password:").pack(pady=5)
        self.password_entry = Entry(self.top, show="*")
        self.password_entry.pack(pady=5)

        Button(self.top, text="Login", command=self.login).pack(pady=15)

    def login(self):
        # Accepts anything and just closes the popup
        self.top.destroy()

