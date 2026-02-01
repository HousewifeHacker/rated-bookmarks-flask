from app import create_app
from app.extensions import db

app = create_app()

with app.app_context():
    db.create_all()

@app.route("/")
def welcome_page():
    from flask import jsonify
    return jsonify(message="Welcome to the Rated Bookmarks API!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)