# 📚 Library Management System (Python + MySQL)

## 1. Project Overview

The **Library Management System (LMS)** is a **menu-driven Python application** connected to a MySQL database for managing a library's book inventory.  

It allows you to:

- Add new books  
- View all books in the catalog  
- Issue a book (mark as Issued)  
- Return a book (mark as Available)  
- Buy a book (mark as Sold with confirmation)  
- Delete a book permanently  
- Search books by Title or Author  

This project is designed to be **simple and clear**, suitable for **12th-standard students** or beginners in Python and MySQL.

---

## 2. Project Requirements

### 2.1 Software

- Python 3.x  
- MySQL Server (8.0 or higher)  
- MySQL Workbench (optional GUI for database management)

### 2.2 Python Packages

- `mysql-connector-python`

Install via terminal:

```bash
pip install mysql-connector-python

3. Database Setup
3.1 Create Database

Open MySQL Workbench, connect to your server, and run:

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

3.2 Create books Table
CREATE TABLE IF NOT EXISTS books (
  BookID INT AUTO_INCREMENT PRIMARY KEY,
  Title VARCHAR(255) NOT NULL,
  Author VARCHAR(255) NOT NULL,
  Price DECIMAL(10,2) NOT NULL,
  Status ENUM('Available','Issued','Sold') NOT NULL DEFAULT 'Available'
);

3.3 Verify Table Creation
SHOW TABLES;
SELECT * FROM books;


You should see the table books listed and empty initially.

4. Python Script Configuration

Open library_management_system.py and update the database credentials:

DB_CONFIG = {
    'host': 'localhost',         # or '127.0.0.1'
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',
    'database': 'library_db'
}


Replace YOUR_MYSQL_PASSWORD with your actual MySQL root password.

5. Running the Program

Open Command Prompt or terminal in the folder containing the Python script.

(Optional) Create a virtual environment:

python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Linux/macOS


Install the MySQL connector if not already installed:

pip install mysql-connector-python


Run the Python script:

python library_management_system.py


Expected output on start:

✅ Database connection successful.
✅ 'books' table checked/created successfully.


The main menu will appear:

1. Add a New Book
2. View All Books in Catalog
3. Issue a Book
4. Return a Book
5. Buy a Book
6. Delete a Book
7. Search for Books
8. Exit Program

6. Testing CRUD Operations
6.1 Add a Book

Select option 1

Enter Title, Author, and Price

6.2 View Books

Select option 2

Displays all books in a formatted table

6.3 Issue a Book

Select option 3

Enter the Book ID

Status changes to Issued

6.4 Return a Book

Select option 4

Enter the Book ID

Status changes to Available

6.5 Buy a Book

Select option 5

Enter the Book ID

Confirm purchase

Status changes to Sold

6.6 Delete a Book

Select option 6

Enter the Book ID

Confirm deletion

Book is removed from the database

6.7 Search a Book

Select option 7

Enter a keyword (Title or Author)

Displays matching results

You can also verify directly in Workbench:

USE library_db;
SELECT * FROM books ORDER BY BookID;

7. Optional Improvements

Enable automatic MySQL service startup on Windows

Add a created_at timestamp column to track book additions

Use cursor = connection.cursor(dictionary=True) for easier data handling

Add logging to save errors and actions to a file

Export database backup via MySQL Workbench

8. Troubleshooting

Access denied: Check DB_CONFIG credentials (user, password, host)

Can't connect: Ensure MySQL service is running and listening on port 3306

Unknown database: Make sure library_db exists

Program crashes: Check Python version and installed packages

No data visible: Use SELECT * FROM books; in Workbench

9. References

Python Official Documentation

MySQL Official Documentation

MySQL Connector Python
