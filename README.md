🏦 Online Bank Management System

A secure Online Bank Management System built with Django. This web application allows users to create accounts, manage transactions, and track balances in an intuitive web interface.

🌟 Features

User Account Management: Register, update, and delete user accounts.

Transactions: Deposit, withdraw, and transfer funds securely.

Balance Tracking: View current balance and transaction history.

Admin Panel: Full control for admin users to manage accounts and monitor activities.

Secure Authentication: Login system with hashed passwords using Django’s built-in authentication.
--------------------------------------------------------------------------------------------------------
🛠️ Technologies Used

Backend Framework: Django

Database: SQLite (default) / MySQL / PostgreSQL (optional)

Frontend: HTML, CSS, Bootstrap

Programming Language: Python 3.x
-------------------------------------------------------------------------
📂 Project Structure
online_bank_management_system/
│
├── home/                 # Django app for banking operations
│   ├── migrations/
│   ├── templates/
│   ├── models.py         # Database models
│   ├── views.py          # Application views
│   ├── urls.py           # App URLs
│   └── ...
├── Login/                 # Django app for login
│   ├── migrations/
│   ├── templates/
│   ├── models.py         # Database models
│   ├── views.py          # Application views
│   ├── urls.py           # App URLs
│   └── ...
├── signup/                 # Django app for banking signup  operations
│   ├── migrations/
│   ├── templates/
│   ├── models.py         # Database models
│   ├── views.py          # Application views
│   ├── urls.py           # App URLs
│   └── ...
├── User/                 # Django app for banking user operations
│   ├── migrations/
│   ├── templates/
│   ├── models.py         # Database models
│   ├── views.py          # Application views
│   ├── urls.py           # App URLs
│   └── ...
├── online_bank/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── manage.py             # Django management script
└── README.md             # Project documentation

🚀 Installation

Clone the repository:

git clone https://github.com/Dk455-sk/online_bank_management_system.git


Navigate to the project folder:
----------------------------------------
cd online_bank_management_system


Create and activate a virtual environment (optional but recommended):

python -m venv env
# Windows
env\Scripts\activate
# macOS/Linux
source env/bin/activate


Apply database migrations:
--------------------------------
python manage.py migrate


Create a superuser (for admin access):
----------------------------------------
python manage.py createsuperuser


Run the development server:
-------------------------------------
python manage.py runserver


Open the app:
Visit http://127.0.0.1:8000/ in your browser.

🎯 Usage

Users can register and login to perform banking operations.

Admin users can manage accounts through Django’s admin panel (http://127.0.0.1:8000/admin/).

Perform deposits, withdrawals, and fund transfers securely.

📌 Contributing

Contributions are welcome!

Fork the repository

Create a new branch: git checkout -b feature/YourFeature

Commit your changes: git commit -m "Add some feature"

Push to your branch: git push origin feature/YourFeature

Open a Pull Request

📄 License

This project is licensed under the MIT License – see the LICENSE
 file for details.

📬 Contact

GitHub: Dk455-sk
Author: Er.Kapildev Surujal
