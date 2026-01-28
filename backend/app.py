from flask import Flask
from api.routes import api
from flask_cors import CORS

from src.db.history_db import init_db
init_db()




app = Flask(__name__)
app.register_blueprint(api)
CORS(app)
if __name__ == "__main__":
    app.run(debug=True, port=5006)
