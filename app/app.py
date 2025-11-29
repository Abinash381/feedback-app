from flask import Flask, render_template_string, request
import mysql.connector

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Feedback Form</title>
<style>
body {
    font-family: Arial, sans-serif;
    background: #f6f8fa;
    margin: 0;
    padding: 30px;
}
.container {
    background: white;
    width: 350px;
    margin: auto;
    padding: 20px;
    border-radius: 10px;
    box-shadow: 0 0 10px rgba(0,0,0,0.1);
}
button {
    background: #007bff;
    color: white;
    border: none;
    padding: 10px 15px;
    border-radius: 6px;
    cursor: pointer;
}
button:hover {
    background: #0056b3;
}
</style>
</head>
<body>
<div class="container">
<h2>Docker Training Feedback</h2>
<form method="POST">
  Name:<br><input type="text" name="name" required><br><br>
  Email:<br><input type="email" name="email" required><br><br>
  How much you learned?<br>
  <input type="radio" name="feedback" value="I learned a lot" required> I learned a lot<br>
  <input type="radio" name="feedback" value="I need to revisit the videos"> I need to revisit the videos<br>
  <input type="radio" name="feedback" value="I need more practicals"> I need more practicals<br><br>

  <button type="submit">Submit</button>
</form>
</div>
</body>
</html>
"""

db_config = {
    "host": "mysql",
    "user": "root",
    "password": "root",
    "database": "feedback_db"
}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO feedback (name, email, message) VALUES (%s, %s, %s)",
            (request.form['name'], request.form['email'], request.form['feedback'])
        )
        conn.commit()
        cursor.close()
        conn.close()
        return "Thank you! Feedback submitted successfully."
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)