# main.py
from flask import Flask

# Import blueprints from routes/*
from routes.home import bp as home_bp
from routes.about import bp as about_bp
from routes.architecture import bp as architecture_bp
from routes.aes import bp as aes_bp
from routes.xor import bp as xor_bp
from routes.visualizations import bp as visual_bp


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    # Minimal config (tweak as needed)
    app.config.update(
        SECRET_KEY="change-me",          # set via env in production
        MAX_CONTENT_LENGTH=16 * 1024 * 1024,  # 16 MB uploads
        ALLOWED_IMAGE_EXTS={".png", ".jpg", ".jpeg"},
    )

    # Register page blueprints
    app.register_blueprint(home_bp)            # /
    app.register_blueprint(about_bp)           # /about
    app.register_blueprint(architecture_bp)    # /architecture
    app.register_blueprint(aes_bp)             # /aes
    app.register_blueprint(xor_bp)             # /xor
    app.register_blueprint(visual_bp)          # /visualizations

    return app


if __name__ == "__main__":
    app = create_app()
    # For local dev; remove debug=True in production
    app.run(host="127.0.0.1", port=5000, debug=True)
