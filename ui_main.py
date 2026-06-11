from tkinter import ttk, messagebox
from ui_customers import CustomersFrame
from ui_tickets import TicketsFrame
from ui_inventory import InventoryFrame
from ui_invoices import InvoicesFrame


class MainApp(ttk.Frame):
    def __init__(self, master, user_info):
        super().__init__(master)
        self.user_info = user_info

        header = ttk.Frame(self)
        header.pack(fill="x", padx=10, pady=10)

        ttk.Label(
            header,
            text=f"IT Fixer Shop Pro  |  Logged in as: {user_info['username']} ({user_info['role']})",
            font=("Segoe UI", 12, "bold")
        ).pack(side="left")

        ttk.Button(header, text="About", command=self.about).pack(side="right")

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        nb.add(CustomersFrame(nb), text="Customers")
        nb.add(TicketsFrame(nb), text="Tickets")
        nb.add(InventoryFrame(nb), text="Inventory")
        nb.add(InvoicesFrame(nb), text="Invoices")

    def about(self):
        messagebox.showinfo(
            "About",
            "IT Fixer Shop Pro\n"
            "- Tkinter GUI\n- SQLite database\n"
            "Demo login: admin / admin123"
        )
