# Inventory Management System

A Django-based inventory management application for tracking products, suppliers, purchases, sales, stock levels, and store performance.

## Features

- User registration, login, logout, and password reset page
- Product and category management
- Supplier management
- Purchase entry and purchase history
- Sales entry, sales history, and returns
- Inventory and low-stock tracking
- Sales, purchase, profit, and store reports
- Dashboard with configurable store settings and currency
- Django administration interface

## Tech Stack

- Python
- Django 5.2
- SQLite
- HTML, CSS, and Django templates

## Project Structure

- `accounts/` - Authentication and account views
- `categories/` - Product category management
- `dashboard/` - Dashboard and store settings
- `main/` - Landing page
- `products/` - Product inventory
- `purchases/` - Purchase orders and stock additions
- `sales/` - Sales orders and sales history
- `suppliers/` - Supplier records
- `reports/` - Inventory and business reports

## Prerequisites

- Python 3.10 or later
- `pip`

## Installation

1. Open a terminal in the project directory.

2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install Django:

   ```powershell
   py -m pip install Django==5.2.7
   ```

4. Apply database migrations:

   ```powershell
   py manage.py migrate
   ```

5. Create an administrator account:

   ```powershell
   py manage.py createsuperuser
   ```

6. Start the development server:

   ```powershell
   py manage.py runserver
   ```

7. Open the application at:

   - Application: `http://127.0.0.1:8000/`
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Optional Dummy Data

The project includes scripts for generating and clearing sample data:

```powershell
py populate_dummy_data.py
py clear_dummy_data.py
```

Run the data-generation script only when you want sample products, suppliers, purchases, and sales in the local database.

## Database

The project uses SQLite through Django's default database configuration. The database file is `db.sqlite3`.

For an existing database, applying migrations and then starting the server is usually sufficient:

```powershell
py manage.py makemigrations
py manage.py migrate
py manage.py runserver
```

## Production Notes

Before deploying, replace the development secret key and database settings, set `DEBUG = False`, and configure `ALLOWED_HOSTS` in `Inventory_Management_System/settings.py`.
