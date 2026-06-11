import tkinter as tk
from tkinter import ttk, messagebox
from db import get_conn


class CustomersFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)

        form = ttk.LabelFrame(self, text="Add Customer")
        form.pack(fill="x", padx=10, pady=10)

        self.name_var = tk.StringVar()
        self.phone_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.search_var = tk.StringVar()

        ttk.Label(form, text="Name").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(form, textvariable=self.name_var, width=30).grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(form, text="Phone").grid(row=0, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(form, textvariable=self.phone_var, width=20).grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(form, text="Email").grid(row=1, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(form, textvariable=self.email_var, width=30).grid(row=1, column=1, padx=6, pady=6)

        ttk.Button(form, text="Save Customer", command=self.save_customer).grid(
            row=1, column=3, padx=6, pady=6, sticky="e"
        )

        search_box = ttk.Frame(self)
        search_box.pack(fill="x", padx=10, pady=(0, 10))

        ttk.Label(search_box, text="Search").pack(side="left")
        ttk.Entry(search_box, textvariable=self.search_var).pack(side="left", padx=6)
        ttk.Button(search_box, text="Go", command=self.refresh).pack(side="left")

        self.tree = ttk.Treeview(self, columns=("id", "name", "phone", "email", "created"), show="headings")
        for col, w in [("id", 60), ("name", 180), ("phone", 140), ("email", 220), ("created", 160)]:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.refresh()

    def save_customer(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showerror("Error", "Customer name is required.")
            return

        with get_conn() as conn:
            conn.execute(
                "INSERT INTO customers(name, phone, email) VALUES (?, ?, ?)",
                (name, self.phone_var.get().strip(), self.email_var.get().strip())
            )

        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.refresh()

    def refresh(self):
        q = self.search_var.get().strip()
        for row in self.tree.get_children():
            self.tree.delete(row)

        with get_conn() as conn:
            if q:
                rows = conn.execute(
                    "SELECT * FROM customers WHERE name LIKE ? OR phone LIKE ? OR email LIKE ? ORDER BY id DESC",
                    (f"%{q}%", f"%{q}%", f"%{q}%")
                ).fetchall()
            else:
                rows = conn.execute("SELECT * FROM customers ORDER BY id DESC").fetchall()

        for r in rows:
            self.tree.insert("", "end", values=(r["id"], r["name"], r["phone"], r["email"], r["created_at"]))
