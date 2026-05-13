"""Flask app factory and main entrypoint."""
from flask import Flask

from common.logger import configure_logging
from routes import chat as chat_route
from routes import classify as classify_route
from routes import summarize as summarize_route


def create_app() -> Flask:
    configure_logging()
    app = Flask(__name__)
    app.register_blueprint(chat_route.bp)
    app.register_blueprint(summarize_route.bp)
    app.register_blueprint(classify_route.bp)
    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
