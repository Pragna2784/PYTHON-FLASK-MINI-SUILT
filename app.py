from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<center><h1>Qs_ Flaskapp </h1></center> <hr>"

if __name__ == '__main__':
    app.run(debug=True)