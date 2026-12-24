
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>AWS Three-Tier Web Application</title>
    </head>
    <body>
        <h1>Welcome to My AWS Web Application</h1>
        <p>Deployed using Flask on Amazon EC2.</p>
        <p>Project: AWS Three-Tier Web Application</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
