# Simple py web app to print "Hello, World!" on browser.
from flask import Flask # import Flask

app = Flask(__name__)   # initialize Flask app

# Retun message "Hello, World!"
@app.route('/')
def hello_world():
    return 'Hello, World!. This is the app working with manual cloud build submit commands'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True) # Run Flask app
