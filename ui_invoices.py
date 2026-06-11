import tkinter as tk
from tkinter import ttk, messagebox
from db import get_conn


class InvoicesFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)

        box = ttk.LabelFrame(self, text="Create Invoice From Ticket")
        box.pack(fill="x", padx=10, pady=10)

        self.ticket_id_var = tk.StringVar()
        self.labor_var = tk.StringVar()
        self.parts_var = tk.StringVar()

        ttk.Label(box, text="Ticket ID").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.ticket_id_var, width=12).grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(box, text="Labor Cost").grid(row=0, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.labor_var, width=12).grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(box, text="Parts Cost").grid(row=1, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.parts_var, width=12).grid(row=1, column=1, padx=6, pady=6)

        ttk.Button(box, text="Generate Invoice", command=self.generate).grid(row=1, column=3, padx=6, pady=6, sticky="e")

        self.tree = ttk.Treeview(self, columns=("id","ticket_id","labor","parts","total","created"), show="headings")
        for col, w in [("id", 60), ("ticket_id", 80), ("labor", 100), ("parts", 100), ("total", 100), ("created", 160)]:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.refresh()

    def generate(self):
        try:
            ticket_id = int(self.ticket_id_var.get().strip())
            labor = float(self.labor_var.get().strip() or "0")
            parts = float(self.parts_var.get().strip() or "0")
        except ValueError:
            messagebox.showerror("Error", "Ticket ID must be integer, costs must be numbers.")
            return

        with get_conn() as conn:
            t = conn.execute("SELECT id FROM tickets WHERE id=?", (ticket_id,)).fetchone()
            if not t:
                messagebox.showerror("Error", "Ticket not found.")
                return

            total = labor + parts
            conn.execute("""
                INSERT OR REPLACE INTO invoices(ticket_id, labor_cost, parts_cost, total)
                VALUES (?, ?, ?, ?)
            """, (ticket_id, labor, parts, total))

        self.ticket_id_var.set("")
        self.labor_var.set("")
        self.parts_var.set("")
        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        with get_conn() as conn:
            rows = conn.execute("SELECT * FROM invoices ORDER BY id DESC").fetchall()

        for r in rows:
            self.tree.insert("", "end", values=(
                r["id"], r["ticket_id"],
                f"{r['labor_cost']:.2f}", f"{r['parts_cost']:.2f}", f"{r['total']:.2f}",
                r["created_at"]
            ))
