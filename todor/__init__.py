from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy #creacion de base de datos

db = SQLAlchemy()

def create_app():

    app = Flask(__name__)

    #configuracion del proyecto
    app.config.from_mapping(
        DEBUG = False,
        SECRET_KEY = 'devtodo', #clave secreta para sesiones
        SQLALCHEMY_DATABASE_URI = 'sqlite:///todolist.db' #de esta manera se crea la base de datos
    )

    db.init_app(app)

    #registrar blueprints
    from . import todo
    app.register_blueprint(todo.bp)

    from . import auth
    app.register_blueprint(auth.bp)

    @app.route('/')
    def index():
        return render_template('index.html')
    

    with app.app_context():
        db.create_all()
    
    return app