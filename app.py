"""
FLASK APPLICATION MAIN FILE
This file controls routing, logic, sessions, cookies,
file upload, and template rendring.
"""
from flask import Flask, render_template, request, redirect, url_for, flash, make_response, session
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = "secret123"
app.config['UPLOAD_FOLDER'] = 'uploads'
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])
#-----HOME PAGE-----    
@app.route('/')
def home():
    """
    Home page route
    Renders tha home.html template
    """
    return render_template('home.html')
#-----VARIABLE PAGE------
@app.route('/hello/<name>')
def hello(name):
    """ 
    Variable route example
    Captures <name> frm URL and displays a personalized message
    """

    return f"Hello {name},welcome to Flask!"
#----LOGIN PAGE----
@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    Login route to handle GET and POST requests
    GET:Display login page
    POST: process login form and store username in session
    """
    if request.method == 'POST':
        username = request.form['username']
        session['user'] = username
        flash("Login Successful!")
        return redirect(url_for('dashboard'))
    return render_template('login.html')
#----DASHBOARD ROUTE-----
@app.route('/dashboard')
def dashboard():
    """
    Dashboard route
    Display a persionalized dashboard using session data
    """   
    user = session.get('user')
    return render_template('dashboard.html', user = user)
#----LOGOUT ROUTE----
@app.route('/logut')
def logut():
    """
    Logout route
    Clears session data and redericts to home page
    """
    session.pop('user', None)  #pop means remove user data from session
    flash("Logged out successfully")
@app.route('/set-cookie')
def set_cookie():
    response = make_response("Cookie has been set")
    """
    set a browser cookie
    """
    
    response.set_cookie('course', 'Flask')
    return response
@app.route('/get-cookie')
def get_cookie():
    """
    Retrieve a browser cookie
    """
    course = request.cookies.get('course')
    return f"Cookie Value is: {course}"
@app.route("/upload", methods = ["get", "post"])
def upload():
    """
    File upload route
    GET: Render upload page
    POST: Hndle file upload, save file, and display flash message
    """
    if request.method == "POST":
        file = request.files.get("file")
        if not file or file.filename == "":
            flash("No file selected", "error")
            return redirect(url_for("upload"))
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
        flash("File uploaded successfully!", "success")
        return redirect(url_for("upload"))
@app.errorhandler(404)
def page_not_found(e):
    """
    Custom 404 error page
    """
    return render_template('404.html'), 404
if __name__ == "__main__":
    """
    Run Flask development server with debug mode enabled
    """
    app.run(debug=True)