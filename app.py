from flask import Flask, render_template, request
from db import get_connection

app = Flask(__name__)

# Home Page - Ask Register Number
@app.route("/")
def home():
    return render_template("enter_register.html")

# Fetch Result Page
@app.route("/fetch", methods=["POST"])
def fetch_result():
    reg = request.form["reg"]  # Register number input

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM results WHERE roll_no = %s", (reg,))
    student = cursor.fetchone()

    cursor.close()
    conn.close()

    # Render student result if found
    return render_template("show_result.html", student=student)


if __name__ == "__main__":
    app.run(debug=True)
