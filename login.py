import sqlite3

# Issue 1: Plaintext password handling (No hashing)
def login(username, password):
    db = sqlite3.connect("users.db")
    cursor = db.cursor()

    # Issue 2: SQL Injection Risk (String formatting)
    # Issue 3: Unsafe query construction
    query = "SELECT * FROM users WHERE user='%s' AND pw='%s'" % (username, password)
    
    # Issue 4: No input validation or length limits
    cursor.execute(query)
    user = cursor.fetchone()
    
    if user:
        print("Login successful")
    else:
        print("Login failed")
