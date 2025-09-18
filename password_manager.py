import sqlite3
import random
import os
import bcrypt
NUM__CHARS = 20
def create_database(db_name):
    conn = None
    try:
        conn = sqlite3.connect(db_name)
        print(f"Database '{db_name}' created and connected successfully.")
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS passwords (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            label TEXT NOT NULL,
                            user TEXT NOT NULL,
                            password TEXT NOT NULL)''')
        print("Table created successfully")
        os.chmod(db_name, 0o600)
    except Exception as e:
        print(e)
    return conn

def get_salt(salt_file="salt.bin"):
    try:
        with open(salt_file, "rb") as f:
            salt = f.readline()
    except Exception as e:
        print(e)
        return False
    return salt

def create_password():
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = "".join(random.choice(characters) for i in range(NUM__CHARS))
    return password

def insert_row(conn, label, user):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM passwords")
        rows = cursor.fetchall()
        for row in rows:
            if row[1] == label and row[2] == user:
                response = input("Entry already exists. Would you like to overwrite? (y/n): ")
                if response.lower() != 'y':
                    print("Inserting Nothing.")
                    return None
                cursor.execute("DELETE FROM passwords WHERE label = ? AND user = ?", (label, user))
        cursor.execute("INSERT INTO passwords (label, user, password) VALUES (?, ?, ?)", (label, user, create_password()))
        conn.commit()
        print("Row inserted successfully.")
    except Exception as e:
        print(e)

def dump_entries(conn):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM passwords")
        rows = cursor.fetchall()
        for row in rows:
            print(row)
    except Exception as e:
        print(e)

def verify_password(pword="default_password", salt_file="salt.bin"):
    salt = get_salt(salt_file)
    if not salt:
        return False
    hashed_pword = bcrypt.hashpw(pword.encode(), salt)
    try:
        with open("hash.bin", "rb") as f:
            stored_hash = f.read()
    except Exception as e:
        print(e)
        return False
    return hashed_pword == stored_hash
    

    return False
if __name__ == "__main__":
    storage_name = ".passwords.db"
    pw_manager = create_database(storage_name)
    while True:
        m_pword = input("Please input password to access manager: ")
        if(not validate_password(m_pword)):
            print("Incorrect Password.")
            continue
        options = input("""------PASSWORD MANAGER---------
                        1- add new password
                        2- print passwords
                        q- quit
                        ----------------------------------
                        """)
        if options == "q":
            break
        if options == "1":
            new_label = input("Please enter the account type/title?")
            new_user = input("Please enter user name")
            new_password = input("Please enter password, if you want one generated type generate")
            insert_row(pw_manager, new_label, new_user)
        if options == "2":
            dump_entries(pw_manager)
        else:
            print("Invalid option, please try again.")
    dump_entries(pw_manager)
    #while True:
        
