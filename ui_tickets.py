import tkinter as tk
from tkinter import ttk, messagebox
from db import get_conn


class TicketsFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)

        top = ttk.LabelFrame(self, text="Create Repair Ticket")
        top.pack(fill="x", padx=10, pady=10)

        self.customer_id_var = tk.StringVar()
        self.device_type_var = tk.StringVar()
        self.device_model_var = tk.StringVar()
        self.issue_var = tk.StringVar()
        self.tech_var = tk.StringVar()
        self.estimate_var = tk.StringVar()

        ttk.Label(top, text="Customer ID").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.customer_id_var, width=12).grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(top, text="Device Type").grid(row=0, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.device_type_var, width=18).grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(top, text="Device Model").grid(row=1, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.device_model_var, width=20).grid(row=1, column=1, padx=6, pady=6)

        ttk.Label(top, text="Issue").grid(row=1, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.issue_var, width=30).grid(row=1, column=3, padx=6, pady=6)

        ttk.Label(top, text="Technician").grid(row=2, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.tech_var, width=20).grid(row=2, column=1, padx=6, pady=6)

        ttk.Label(top, text="Estimate ($)").grid(row=2, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(top, textvariable=self.estimate_var, width=12).grid(row=2, column=3, padx=6, pady=6, sticky="w")

        ttk.Button(top, text="Create Ticket", command=self.create_ticket).grid(row=2, column=3, padx=6, pady=6, sticky="e")

        mid = ttk.Frame(self)
        mid.pack(fill="x", padx=10)

        ttk.Label(mid, text="Status").pack(side="left")
        self.status_filter = tk.StringVar(value="ALL")
        status_combo = ttk.Combobox(mid, textvariable=self.status_filter,
                                    values=["ALL", "NEW", "IN_PROGRESS", "DONE", "CANCELLED"],
                                    width=14, state="readonly")
        status_combo.pack(side="left", padx=6)
        ttk.Button(mid, text="Refresh", command=self.refresh).pack(side="left")

        self.tree = ttk.Treeview(
            self,
            columns=("id","customer_id","device","model","issue","status","tech","estimate","created"),
            show="headings"
        )
        cols = [
            ("id", 60), ("customer_id", 90), ("device", 110), ("model", 120),
            ("issue", 240), ("status", 110), ("tech", 130), ("estimate", 90), ("created", 160)
        ]
        for c, w in cols:
            self.tree.heading(c, text=c.upper())
            self.tree.column(c, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        bottom = ttk.LabelFrame(self, text="Update Selected Ticket")
        bottom.pack(fill="x", padx=10, pady=(0, 10))

        self.new_status_var = tk.StringVar(value="IN_PROGRESS")
        ttk.Label(bottom, text="New Status").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Combobox(bottom, textvariable=self.new_status_var,
                     values=["NEW", "IN_PROGRESS", "DONE", "CANCELLED"],
                     width=14, state="readonly").grid(row=0, column=1, padx=6, pady=6)

        ttk.Button(bottom, text="Apply Status", command=self.apply_status).grid(row=0, column=3, padx=6, pady=6, sticky="e")

        self.refresh()

    def create_ticket(self):
        try:
            customer_id = int(self.customer_id_var.get().strip())
        except ValueError:
            messagebox.showerror("Error", "Customer ID must be a number. Add customer first in Customers tab.")
            return

        device_type = self.device_type_var.get().strip()
        issue = self.issue_var.get().strip()
        if not device_type or not issue:
            messagebox.showerror("Error", "Device Type and Issue are required.")
            return

        try:
            estimate = float(self.estimate_var.get().strip() or "0")
        except ValueError:
            messagebox.showerror("Error", "Estimate must be a number.")
            return

        with get_conn() as conn:
            exists = conn.execute("SELECT id FROM customers WHERE id=?", (customer_id,)).fetchone()
            if not exists:
                messagebox.showerror("Error", "Customer not found. Create the customer first.")
                return

            conn.execute("""
                INSERT INTO tickets(customer_id, device_type, device_model, issue, technician, estimate)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (customer_id, device_type, self.device_model_var.get().strip(),
                  issue, self.tech_var.get().strip(), estimate))

        self.customer_id_var.set("")
        self.device_type_var.set("")
        self.device_model_var.set("")
        self.issue_var.set("")
        self.tech_var.set("")
        self.estimate_var.set("")
        self.refresh()

    def apply_status(self):
        sel = self.tree.selection()
        if not sel:
            return
        values = self.tree.item(sel[0])["values"]
        ticket_id = values[0]
        new_status = self.new_status_var.get().strip()

        with get_conn() as conn:
            conn.execute("UPDATE tickets SET status=? WHERE id=?", (new_status, ticket_id))
        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        status = self.status_filter.get()
        with get_conn() as conn:
            if status == "ALL":
                rows = conn.execute("SELECT * FROM tickets ORDER BY id DESC").fetchall()
            else:
                rows = conn.execute("SELECT * FROM tickets WHERE status=? ORDER BY id DESC", (status,)).fetchall()

        for r in rows:
            self.tree.insert("", "end", values=(
                r["id"], r["customer_id"], r["device_type"], r["device_model"], r["issue"],
                r["status"], r["technician"], f"{r['estimate']:.2f}", r["created_at"]
            ))
