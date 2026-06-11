import tkinter as tk
from tkinter import ttk, messagebox

from db import init_db
from auth import check_login
from ui_main import MainApp


class LoginWindow(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)
        master.title("IT Fixer Shop - Login")
        master.geometry("420x240")

        self.username = tk.StringVar()
        self.password = tk.StringVar()

        card = ttk.LabelFrame(self, text="Login")
        card.pack(fill="both", expand=True, padx=12, pady=12)

        ttk.Label(card, text="Username").grid(row=0, column=0, padx=8, pady=10, sticky="w")
        ttk.Entry(card, textvariable=self.username, width=28).grid(row=0, column=1, padx=8, pady=10)

        ttk.Label(card, text="Password").grid(row=1, column=0, padx=8, pady=10, sticky="w")
        ttk.Entry(card, textvariable=self.password, width=28, show="*").grid(row=1, column=1, padx=8, pady=10)

        ttk.Button(card, text="Login", command=self.do_login).grid(row=2, column=1, padx=8, pady=12, sticky="e")

        ttk.Label(self, text="Demo: admin / admin123").pack(pady=(0, 8))
        self.pack(fill="both", expand=True)

    def do_login(self):
        user = check_login(self.username.get(), self.password.get())
        if not user:
            messagebox.showerror("Login failed", "Wrong username or password.")
            return

        for w in self.master.winfo_children():
            w.destroy()

        self.master.title("IT Fixer Shop - Pro System")
        self.master.geometry("1100x650")
        app = MainApp(self.master, user)
        app.pack(fill="both", expand=True)


def main():
    init_db()
    root = tk.Tk()

    style = ttk.Style()
    try:
        style.theme_use("clam")
    except Exception:
        pass

    LoginWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
