import sqlite3
import subprocess

API_SECRET = "sk-live-999999999999999999999999"

def get_user(username):
    conn = sqlite3.connect("app.db")
    # SQL Injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return conn.execute(query).fetchall()

def run_cmd(user_input):
    # Command Injection & eval
    subprocess.run(f"echo {user_input}", shell=True)
    return eval(user_input)
