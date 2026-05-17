from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def main():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template('about.html')

@app.route("/packages", defaults={"": ""}, methods=['GET', 'POST'])
def browse():
    pass


@app.route("/packages/<name>")
def package(name=None):
    return render_template("package.html", package_name=name)