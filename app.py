from flask import Flask, render_template, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/course")
def course():
    return "<h1>Courses Page</h1><ul><li>ct</li><li>it</li><li>AIML</li></ul>"



@app.route("/about")
def about():
    return "<h1>About Us</h1><p>Information Technology (IT) is a rapidly growing field that focuses </P>"

@app.route("/contact")
def contact():
    return "<h1>Contact Page</h1><p>987654321</p>"

@app.route("/gallery")
def gallery():
    return '''
        <h1>My Gallery Page</h1>
        <img src="/static/images/p1.jpeg" width="300">
    '''

if __name__ == "__main__":
    app.run(debug=True)
