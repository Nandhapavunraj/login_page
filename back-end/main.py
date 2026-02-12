from flask import Flask
from app.api.v1.endpoints.login import auth_bp # Neenga ezhuthuna login file

app = Flask(__name__)

# Intha line thaan login endpoint-ah active pannum
app.register_blueprint(auth_bp, url_prefix="/api/v1")

if __name__ == "__main__":
    app.run(debug=True)