import tkinter as tk
from tkinter import ttk, messagebox
from db import get_conn


class InventoryFrame(ttk.Frame):
    def __init__(self, master):
        super().__init__(master)

        box = ttk.LabelFrame(self, text="Inventory Parts")
        box.pack(fill="x", padx=10, pady=10)

        self.part_var = tk.StringVar()
        self.stock_var = tk.StringVar()
        self.price_var = tk.StringVar()

        ttk.Label(box, text="Part Name").grid(row=0, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.part_var, width=30).grid(row=0, column=1, padx=6, pady=6)

        ttk.Label(box, text="Stock").grid(row=0, column=2, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.stock_var, width=10).grid(row=0, column=3, padx=6, pady=6)

        ttk.Label(box, text="Unit Price").grid(row=1, column=0, padx=6, pady=6, sticky="w")
        ttk.Entry(box, textvariable=self.price_var, width=15).grid(row=1, column=1, padx=6, pady=6)

        ttk.Button(box, text="Add/Update", command=self.add_update).grid(row=1, column=3, padx=6, pady=6, sticky="e")

        self.tree = ttk.Treeview(self, columns=("id", "part", "stock", "price"), show="headings")
        for col, w in [("id", 60), ("part", 240), ("stock", 90), ("price", 110)]:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        ttk.Button(self, text="Delete Selected", command=self.delete_selected).pack(pady=(0, 10))

        self.refresh()

    def add_update(self):
        part = self.part_var.get().strip()
        if not part:
            messagebox.showerror("Error", "Part name required.")
            return

        try:
            stock = int(self.stock_var.get().strip() or "0")
            price = float(self.price_var.get().strip() or "0")
        except ValueError:
            messagebox.showerror("Error", "Stock must be integer and price must be number.")
            return

        with get_conn() as conn:
            existing = conn.execute("SELECT id FROM inventory WHERE part_name=?", (part,)).fetchone()
            if existing:
                conn.execute("UPDATE inventory SET stock=?, unit_price=? WHERE part_name=?", (stock, price, part))
            else:
                conn.execute("INSERT INTO inventory(part_name, stock, unit_price) VALUES (?, ?, ?)", (part, stock, price))

        self.part_var.set("")
        self.stock_var.set("")
        self.price_var.set("")
        self.refresh()

    def delete_selected(self):
        sel = self.tree.selection()
        if not sel:
            return
        item = self.tree.item(sel[0])["values"]
        inv_id = item[0]
        with get_conn() as conn:
            conn.execute("DELETE FROM inventory WHERE id=?", (inv_id,))
        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        with get_conn() as conn:
            rows = conn.execute("SELECT * FROM inventory ORDER BY id DESC").fetchall()
        for r in rows:
            self.tree.insert("", "end", values=(r["id"], r["part_name"], r["stock"], f"{r['unit_price']:.2f}"))
