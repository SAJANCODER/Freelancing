# ==============================================================================
# Python-MySQL Library Management System (LMS) - 12th Standard Focus
#
# Tohis program is a menu-driven application fr managing a library's book inventory.
# It uses Python to interact with a MySQL database.
#
# Key Features:
# - Connects to MySQL using mysql.connector.
# - Manages 'books' table with BookID, Title, Author, Price, Status.
# - Provides options to Add, View, Issue, Return, Delete, Search books.
# - NEW FEATURE: Option to "Buy a Book" (removes from inventory).
# - Designed for clarity and simplicity, suitable for 12th-standard understanding.
#
# IMPORTANT SETUP STEPS:
# 1. Install MySQL Connector: Open your terminal/command prompt and type:
#    pip install mysql-connector-python
# 2. MySQL Database: Ensure you have a running MySQL server.
#    Create a database (e.g., 'library_db') in MySQL using phpMyAdmin or MySQL Workbench.
# 3. Update Credentials: Replace 'your_mysql_password' in DB_CONFIG below with your actual MySQL password.
# ==============================================================================

import mysql.connector # This is the library to connect Python with MySQL

# --- SECTION 1: DATABASE CONFIGURATION AND CONNECTION ---
# ==============================================================================

DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '1234', # CHANGE THIS TO YOUR MYSQL PASSWORD
    'database': 'library_db'
}

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            database=DB_CONFIG['database']
        )
        if connection.is_connected():
            print("\n✅ Database connection successful.")
            return connection
        else:
            print("❌ Database connection failed: Not connected.")
            return None
    except mysql.connector.Error as err:
        print(f"❌ Error connecting to MySQL database: {err}")
        print("Please check your DB_CONFIG details, ensure MySQL server is running, and the database exists.")
        return None

def close_db_connection(connection_obj):
    if connection_obj and connection_obj.is_connected():
        connection_obj.close()
        print("✅ Database connection closed.")

def setup_library_tables():
    print("\n--- Initializing Library Database Tables ---")
    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot set up tables: No database connection.")
        return False
    cursor = connection.cursor()
    try:
        create_table_query = """
        CREATE TABLE IF NOT EXISTS books (
            BookID INT AUTO_INCREMENT PRIMARY KEY,
            Title VARCHAR(255) NOT NULL,
            Author VARCHAR(255) NOT NULL,
            Price DECIMAL(10, 2) NOT NULL,
            Status ENUM('Available', 'Issued', 'Sold') NOT NULL DEFAULT 'Available'
        )
        """
        cursor.execute(create_table_query)
        connection.commit()
        print("✅ 'books' table checked/created successfully.")
        return True
    except mysql.connector.Error as err:
        print(f"❌ Error creating/checking 'books' table: {err}")
        connection.rollback()
        return False
    finally:
        if cursor:
            cursor.close()
        close_db_connection(connection)

# --- SECTION 2: HELPER FUNCTIONS FOR USER INPUT ---
# ==============================================================================

def get_valid_string_input(prompt_message):
    while True:
        user_input = input(prompt_message).strip()
        if user_input:
            return user_input
        else:
            print("🔴 Input cannot be empty. Please provide a value.")

def get_valid_float_input(prompt_message):
    while True:
        try:
            user_input = float(input(prompt_message).strip())
            if user_input >= 0:
                return user_input
            else:
                print("🔴 Price cannot be negative. Please enter a positive value.")
        except ValueError:
            print("🔴 Invalid input. Please enter a valid number (e.g., 25.50).")

def get_valid_integer_input(prompt_message):
    while True:
        try:
            user_input = int(input(prompt_message).strip())
            if user_input > 0:
                return user_input
            else:
                print("🔴 ID must be a positive whole number. Please try again.")
        except ValueError:
            print("🔴 Invalid input. Please enter a valid whole number (e.g., 5).")

# --- SECTION 3: LIBRARY CORE FUNCTIONALITIES (BOOK MANAGEMENT) ---
# ==============================================================================

def add_new_book_to_library():
    print("\n" + "="*40)
    print("        ➕ ADD NEW BOOK TO LIBRARY        ")
    print("="*40)
    title = get_valid_string_input("Enter Book Title: ")
    author = get_valid_string_input("Enter Author Name: ")
    price = get_valid_float_input("Enter Book Price (e.g., 150.75): ")

    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot add book: No database connection.")
        return

    cursor = connection.cursor()
    try:
        insert_query = "INSERT INTO books (Title, Author, Price, Status) VALUES (%s, %s, %s, 'Available')"
        book_data = (title, author, price)
        cursor.execute(insert_query, book_data)
        connection.commit()
        print(f"\n✅ Book '{title}' by {author} (Price: ${price:.2f}) added successfully!")
    except mysql.connector.Error as err:
        print(f"❌ Error adding book: {err}")
        connection.rollback()
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

def display_all_books_in_catalog():
    print("\n" + "="*50)
    print("        📚 CURRENT LIBRARY CATALOGUE        ")
    print("="*50)

    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot display books: No database connection.")
        return

    cursor = connection.cursor()
    try:
        select_query = "SELECT BookID, Title, Author, Price, Status FROM books ORDER BY BookID"
        cursor.execute(select_query)
        books = cursor.fetchall()

        if not books:
            print("ℹ️ The library currently has no books.")
            return

        print("-" * 95)
        print(f"| {'ID':<5} | {'TITLE':<30} | {'AUTHOR':<20} | {'PRICE':<10} | {'STATUS':<10} |")
        print("-" * 95)

        for book_record in books:
            book_id, title, author, price, status = book_record
            display_title = (title[:27] + '...') if len(title) > 30 else title
            display_author = (author[:17] + '...') if len(author) > 20 else author
            print(f"| {book_id:<5} | {display_title:<30} | {display_author:<20} | ${price:<8.2f} | {status:<10} |")
        print("-" * 95)
    except mysql.connector.Error as err:
        print(f"❌ Error fetching books: {err}")
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

def find_book_details_by_id(book_id_to_find):
    connection = get_db_connection()
    if connection is None:
        return None
    cursor = connection.cursor()
    try:
        select_query = "SELECT BookID, Title, Author, Price, Status FROM books WHERE BookID = %s"
        cursor.execute(select_query, (book_id_to_find,))
        book_record = cursor.fetchone()
        return book_record
    except mysql.connector.Error as err:
        print(f"❌ Error finding book: {err}")
        return None
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

def update_book_status_in_library(new_status_value):
    action_description = ""
    if new_status_value == 'Issued':
        action_description = "ISSUE"
    elif new_status_value == 'Available':
        action_description = "RETURN"
    elif new_status_value == 'Sold':
        action_description = "BUY"

    print(f"\n" + "="*40)
    print(f"        🔄 {action_description} BOOK        ")
    print("="*40)
    book_id_to_update = get_valid_integer_input(f"Enter the Book ID to {action_description.lower()}: ")

    book_info = find_book_details_by_id(book_id_to_update)
    if book_info is None:
        print(f"❌ Error: No book found with ID {book_id_to_update}.")
        return

    current_status = book_info[4]
    book_title = book_info[1]
    book_price = book_info[3]

    if new_status_value == 'Sold':
        if current_status != 'Available':
            print(f"⚠️ Book ID {book_id_to_update} ('{book_title}') is currently '{current_status}'. Only 'Available' books can be bought.")
            return
        print(f"\n--- Confirm Purchase ---")
        print(f"Book: '{book_title}' (ID: {book_id_to_update})")
        print(f"Price: ${book_price:.2f}")
        confirm_purchase = get_valid_string_input("Confirm purchase? (Type 'yes' to proceed): ").lower()
        if confirm_purchase != 'yes':
            print("Purchase cancelled.")
            return
    elif current_status == new_status_value:
        print(f"ℹ️ Book ID {book_id_to_update} ('{book_title}') is already '{new_status_value}'. No change needed.")
        return

    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot update book status: No database connection.")
        return

    cursor = connection.cursor()
    try:
        update_query = "UPDATE books SET Status = %s WHERE BookID = %s"
        cursor.execute(update_query, (new_status_value, book_id_to_update))
        connection.commit()
        if cursor.rowcount > 0:
            if new_status_value == 'Sold':
                print(f"\n✅ Book ID {book_id_to_update} ('{book_title}') successfully SOLD for ${book_price:.2f}!")
            else:
                print(f"\n✅ Book ID {book_id_to_update} ('{book_title}') status successfully updated to '{new_status_value}'.")
        else:
            print(f"❌ Failed to update status for Book ID {book_id_to_update}. Book might have been removed.")
    except mysql.connector.Error as err:
        print(f"❌ Error updating book status: {err}")
        connection.rollback()
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

def remove_book_from_library():
    print("\n" + "="*40)
    print("          🗑️ DELETE BOOK          ")
    print("="*40)
    book_id_to_delete = get_valid_integer_input("Enter the Book ID to delete: ")

    book_info = find_book_details_by_id(book_id_to_delete)
    if book_info is None:
        print(f"❌ Error: No book found with ID {book_id_to_delete}.")
        return

    print(f"\nFound Book: ID={book_info[0]}, Title='{book_info[1]}', Author='{book_info[2]}', Status='{book_info[4]}'")
    confirm_delete = get_valid_string_input("Are you absolutely sure you want to delete this book? (Type 'yes' to confirm): ").lower()
    if confirm_delete != 'yes':
        print("Operation cancelled. Book not deleted.")
        return

    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot delete book: No database connection.")
        return

    cursor = connection.cursor()
    try:
        delete_query = "DELETE FROM books WHERE BookID = %s"
        cursor.execute(delete_query, (book_id_to_delete,))
        connection.commit()
        if cursor.rowcount > 0:
            print(f"\n✅ Book ID {book_id_to_delete} ('{book_info[1]}') successfully deleted from the library.")
        else:
            print(f"❌ Failed to delete Book ID {book_id_to_delete}. It might have already been removed.")
    except mysql.connector.Error as err:
        print(f"❌ Error deleting book: {err}")
        connection.rollback()
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

def search_for_books_in_catalog():
    print("\n" + "="*40)
    print("          🔎 SEARCH BOOKS          ")
    print("="*40)
    search_keyword = get_valid_string_input("Enter a keyword to search by Title or Author: ")
    connection = get_db_connection()
    if connection is None:
        print("❌ Cannot search books: No database connection.")
        return

    cursor = connection.cursor()
    try:
        search_query = """
        SELECT BookID, Title, Author, Price, Status 
        FROM books 
        WHERE LOWER(Title) LIKE %s OR LOWER(Author) LIKE %s 
        ORDER BY BookID
        """
        search_pattern = f"%{search_keyword.lower()}%"
        cursor.execute(search_query, (search_pattern, search_pattern))
        results = cursor.fetchall()
        if not results:
            print(f"\nℹ️ No books found matching '{search_keyword}' in Title or Author.")
            return
        print(f"\n--- Search Results for '{search_keyword}' ---")
        print("-" * 95)
        print(f"| {'ID':<5} | {'TITLE':<30} | {'AUTHOR':<20} | {'PRICE':<10} | {'STATUS':<10} |")
        print("-" * 95)
        for book_record in results:
            book_id, title, author, price, status = book_record
            display_title = (title[:27] + '...') if len(title) > 30 else title
            display_author = (author[:17] + '...') if len(author) > 20 else author
            print(f"| {book_id:<5} | {display_title:<30} | {display_author:<20} | ${price:<8.2f} | {status:<10} |")
        print("-" * 95)
    except mysql.connector.Error as err:
        print(f"❌ Error during search: {err}")
    finally:
        if cursor: cursor.close()
        close_db_connection(connection)

# --- SECTION 4: MAIN PROGRAM MENU AND EXECUTION ---
# ==============================================================================

def display_main_menu_options():
    print("\n" + "="*40)
    print("    📚 MAIN LIBRARY MENU 📚")
    print("="*40)
    print("1. Add a New Book")
    print("2. View All Books in Catalog")
    print("3. Issue a Book (Change Status to 'Issued')")
    print("4. Return a Book (Change Status to 'Available')")
    print("5. Buy a Book (Change Status to 'Sold')")
    print("6. Delete a Book from Library (Permanent Removal)")
    print("7. Search for Books by Title/Author")
    print("8. Exit Program")
    print("="*40)

def start_library_management_system():
    print("\n" + "="*60)
    print("           WELCOME TO THE LIBRARY MANAGEMENT SYSTEM!          ")
    print("="*60)
    if not setup_library_tables():
        print("❌ Critical error: Database setup failed. Exiting program.")
        return
    while True:
        display_main_menu_options()
        user_choice = input("Please enter your choice (1-8): ").strip()
        if user_choice == '1':
            add_new_book_to_library()
        elif user_choice == '2':
            display_all_books_in_catalog()
        elif user_choice == '3':
            update_book_status_in_library('Issued')
        elif user_choice == '4':
            update_book_status_in_library('Available')
        elif user_choice == '5':
            update_book_status_in_library('Sold')
        elif user_choice == '6':
            remove_book_from_library()
        elif user_choice == '7':
            search_for_books_in_catalog()
        elif user_choice == '8':
            print("\n" + "="*60)
            print("       👋 Thank you for using the Library Management System!      ")
            print("              Program exiting. Goodbye!               ")
            print("="*60)
            break
        else:
            print("🔴 Invalid choice. Please enter a number between 1 and 8.")
        if user_choice != '8':
            input("\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    start_library_management_system()
# ==============================================================================
# END OF PYTHON PROGRAM CODE
# ==============================================================================
