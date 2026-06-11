# ITFixerShop Pro

A Python desktop application for managing a small IT repair shop.

## Features

- Manage customers
- Manage repair tickets
- Manage inventory
- Create invoices
- Store data using SQLite database
- Simple admin login system

## Technologies Used

- Python
- Tkinter
- SQLite
- PyCharm

## How to Run

1. Install Python.
2. Download or clone this project.
3. Open the project folder in PyCharm.
4. Run:

```bash
python main.py
```

## Demo Login

```text
Username: admin
Password: admin123
```

## Project Files

- `main.py` - starts the application
- `db.py` - database connection and table creation
- `auth.py` - login/authentication logic
- `ui_main.py` - main dashboard window
- `ui_customers.py` - customers screen
- `ui_inventory.py` - inventory screen
- `ui_tickets.py` - repair tickets screen
- `ui_invoices.py` - invoices screen

## Notes

- The database file `itfixer_shop.db` is created automatically when the application runs.
- No external libraries are required. The project uses Python standard libraries only.
