from flask import Flask, render_template, request  #imports Flask classes and helpers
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
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            return "Please fill all fields!"

        if len(password) < 8:
            return "Password must be at least 8 characters!"

        if '@' not in email or '.' not in email:
            return "Please enter a valid email address!"

        return f"Welcome {username}! Registration received."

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