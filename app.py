from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")

def home():
    return "Hello from Python + MySQL"

@app.route("/db")
def db():
    connection = mysql.connector.connect(
        host="db",
        user="user",
        password="password",
        database="mydb"
    )

    cursor = connection.cursor()
    cursor.execute("SELECT 'Database Connected'")
    result = cursor.fetchone()

    return result[0]

app.run(host="0.0.0.0", port=5000)
