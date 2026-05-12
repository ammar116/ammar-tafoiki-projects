from requests import get
from flask import Flask
def get_pic_url():
    response = get("https://dog.ceo/api/breeds/image/random")

    data = response.json()

    pic_url = data["message"]

    return pic_url

app = Flask(__name__)

@app.route("/dog")
def index():
    pic_url = get_pic_url()
    return f"""
            <html>
                <head>
                    <title>Random Dog</title>
                </head>
                <body style="text-align:center; font-family:sans-serif;">
                    <h1>🐶 Random Dog Generator 🐶</h1>
                    <img src="{pic_url}" style="max-width:500px; border-radius:15px;"/>
                </body>
            </html>
        """

app.run()

