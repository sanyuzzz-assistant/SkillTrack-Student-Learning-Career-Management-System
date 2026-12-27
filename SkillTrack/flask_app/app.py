from flask import Flask  #imports flask class

app = Flask(__name__)    #creates flask application

@app.route('/')   #defines url of home page
def home():       #function of homepage
    return "Welcome to SkillTrack!"  #shows messange in browser

if __name__ == '__main__':
    app.run(debug=True)   #continues development server

    """
    flask is a web framework in python
    it is a basic structue to create web application
    """