from flask import Flask, render_template
import requests

all_posts = requests.get("https://api.npoint.io/bac21f882ba4b724a656").json()

app = Flask(__name__)

@app.route('/')
def get_all_posts():
    return render_template("index.html", posts=all_posts)

@app.route('/post/<id>')
def get_post(id):
    post = all_posts[int(id)-1]
    return render_template("post.html", content=post)

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    app.run(debug=True)