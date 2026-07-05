from database import cursor

# Register User
def register_user(username, email, password):
    cursor.execute(
        """
        INSERT INTO users(username,email,password)
        VALUES(%s,%s,%s)
        """,
        (username, email, password)
    )

# Login User
def login_user(email, password):
    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=%s AND password=%s
        """,
        (email, password)
    )

    return cursor.fetchone()