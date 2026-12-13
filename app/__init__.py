from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object('config')

    # Import and register Blueprints, if any
    from app.routes import main
    app.register_blueprint(main)

    return app
