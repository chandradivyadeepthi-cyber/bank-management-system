#  Bank Management System

A **console-based Bank Management System** developed using **Python** and **MySQL**. This project simulates basic banking operations such as account creation, deposits, withdrawals, balance inquiry, fund transfers, PIN management, and mini statements.

The project follows a modular structure by separating the database connection, banking operations, and main application logic into different Python files.

---

# Features

* Create a new bank account
* Login using Account Number and PIN
* Check account balance
* Deposit money
* Withdraw money
* Transfer money between accounts
* Change account PIN
* View mini statement (last transactions)
* Menu-driven console interface
* MySQL database integration
* Transaction management using Commit and Rollback

---

#  Technologies Used

* Python 3
* MySQL
* mysql-connector-python

---

#  Project Structure

```
Bank-Management-System/
│
├── main.py                  # Main application
├── bank_operations.py       # Banking operations
├── connection.py            # Database connection
├── database.sql             # Database schema
├── README.md
├── requirements.txt
├── .gitignore
└── output.txt               # Sample program output
```

---

#  Database

The project uses a MySQL database named:

```
our_bank
```

Main tables:

* `accounts_details`
* `mini_statement`

---

#  How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Bank-Management-System.git
```

### 2. Move into the project folder

```bash
cd Bank-Management-System
```

### 3. Install the required package

```bash
pip install -r requirements.txt
```

### 4. Create the database

Run the SQL commands provided in `database.sql`.

### 5. Configure MySQL

Update the database credentials inside `connection.py`.

```python
host="localhost"
user="root"
password="your_password"
database="our_bank"
```

### 6. Run the project

```bash
python main.py
```

---

# Functionalities

### Account Creation

* Collects customer details
* Generates a unique account number
* Stores customer information in MySQL

### Account Login

* Authenticates using Account Number and PIN

### Deposit

* Updates account balance
* Records transaction in mini statement

### Withdrawal

* Deducts amount from account balance
* Stores transaction history

### Balance Inquiry

* Displays customer details and available balance

### Fund Transfer

* Transfers money from one account to another
* Uses database transactions (Commit/Rollback)

### PIN Change

* Allows users to securely update their PIN

### Mini Statement

Displays recent banking activities including:

* Balance enquiry
* Deposit
* Withdrawal

---

#  Concepts Used

* Python Classes & Objects
* Modular Programming
* Functions & Methods
* SQL CRUD Operations
* Parameterized Queries
* MySQL Connector
* Exception Handling
* Transactions (Commit & Rollback)
* Loops and Conditional Statements

---

#  Sample Output

A sample execution of the project is available in **output.txt**.

---

#  Future Improvements

* Prevent withdrawal when balance is insufficient
* Transaction history with date and time
* Account deletion
* Customer profile update
* Password/PIN encryption
* Login attempt limit
* Admin dashboard
* Interest calculation
* Email/SMS notifications
* Graphical User Interface (GUI)
* REST API version using Flask

---

#  Author

**Divya Deepthi Chandra**

Aspiring Software Developer | Python | MySQL | Data Structures & Algorithms | AI Enthusiast

---

# Project Purpose

This project was developed to strengthen practical knowledge of:

* Python Programming
* Object-Oriented Programming
* MySQL Database Integration
* SQL Queries
* Transaction Handling
* Building real-world console applications

It serves as a beginner-friendly banking application demonstrating how Python interacts with a relational database.
# bank-management-system
