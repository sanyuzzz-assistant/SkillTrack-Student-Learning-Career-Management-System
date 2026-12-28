from flask import Flask  #imports flask class
from flask import Flask, render_template
app = Flask(__name__)    #creates flask application

@app.route('/')
def home():
    return render_template('home.html')
    return "welcome to SkillTrack!"

@app.route('/about')   #defines url of home page
def about():       #function of homepage
    return render_template('about.html')
    return "This is SkillTrack project"  #shows messange in browser

if __name__ == '__main__':
    app.run(debug=True)   #continues development server

    """
    flask is a web framework in python
    it is a basic structue to create web application
    """