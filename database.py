import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    conn = psycopg2.connect(DATABASE_URL, sslmode="require")
    conn.autocommit = True
    return conn


# -----------------------------
# Register User
# -----------------------------
def register_user(username, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO users (username, email, password)
        VALUES (%s, %s, %s)
    """, (username, email, password))

    cursor.close()
    conn.close()


# -----------------------------
# Login User
# -----------------------------
def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE email=%s AND password=%s
    """, (email, password))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user


# -----------------------------
# Get Prediction
# -----------------------------
def get_prediction(weather, traffic, speed, road, time):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT risk
        FROM "Accident_prediction"
        WHERE weather=%s
        AND traffic=%s
        AND road=%s
        AND time=%s
        ORDER BY ABS(speed-%s)
        LIMIT 1
    """, (weather, traffic, road, time, speed))

    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return result[0]
    else:
        return "No Matching Data"


# -----------------------------
# Save Prediction
# -----------------------------
def save_prediction(email, weather, traffic, speed, road, time, prediction):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions
        (email, weather, traffic, speed, road, time, prediction)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (email, weather, traffic, speed, road, time, prediction))

    cursor.close()
    conn.close()


# -----------------------------
# History
# -----------------------------
def get_history(email):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT weather, traffic, speed, road, time, prediction
        FROM predictions
        WHERE email=%s
        ORDER BY id DESC
    """, (email,))

    history = cursor.fetchall()

    cursor.close()
    conn.close()

    return history