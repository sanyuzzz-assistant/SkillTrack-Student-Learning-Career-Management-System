import mysql.connector
from flask import Flask, render_template, request  #imports Flask classes and helpers
from db import get_db_connection
from werkzeug.security import generate_password_hash

app = Flask(__name__)    #creates flask application

@app.route('/')
def home():
    return render_template('home.html')
    return "welcome to SkillTrack!"

@app.route('/about')   #defines url of home page
def about():       #function of homepage
    return render_template('about.html')
    return "This is SkillTrack project"  #shows messange in browser

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        full_name = request.form.get('full_name')
        email = request.form.get('email')
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role')

        # Check empty fields
        if not all([full_name, email, username, password, confirm_password]):
            return "Please fill all fields!"

        # Check email
        if '@' not in email or '.' not in email:
            return "Please enter a valid email!"

        # Check password length
        if len(password) < 8:
            return "Password must be at least 8 characters!"

        # Check password match
        if password != confirm_password:
            return "Passwords do not match!"

        # Hash the password
        hashed_password = generate_password_hash(password)

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO users
                (username, email, password, full_name, role)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (username, email, hashed_password, full_name, role)

            cursor.execute(query, values)

            connection.commit()

            cursor.close()
            connection.close()

            return "Registration Successful!"

        except Exception as error:
            return f"Registration Failed: {error}"

    return render_template('register.html')

@app.route('/login', methods=['GET'])
def login():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(debug=True)   #continues development server

    """
    flask is a web framework in python
    it is a basic structue to create web application
    """