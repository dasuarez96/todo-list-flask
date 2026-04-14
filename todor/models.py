from todor import db    

class User(db.Model): #el nombre de la clase representa el nombre de la tabla en la base de datos y cada uno de los atributos como id, username y password representa una columna de la tabla
    id = db.Column(db.Integer, primary_key=True) #ya esta diseñado el primer campo
    username = db.Column(db.String(20), unique=True, nullable = False) #nombre de usuario
    password = db.Column(db.Text, nullable=False) #contraseña

    def __init__(self,username, password):
        self.username = username 
        self.password = password 

    def __repr__(self):
        return f'<User: {self.username}>'
    
class Todo(db.Model): #el nombre de la clase representa el nombre de la tabla en la base de datos y cada uno de los atributos como id, username y password representa una columna de la tabla
    id = db.Column(db.Integer, primary_key=True) #ya esta diseñado el primer campo
    create_by = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False) #relacion con la tabla user
    title = db.Column(db.String(100), nullable = False) #titulo de la tarea
    desc = db.Column(db.Text) #descripcion de la tarea 
    state = db.Column(db.Boolean, default=False) #estado de la tarea

    def __init__(self,create_by, title, desc, state=False): #constructor de la clase
        self.create_by = create_by 
        self.title = title 
        self.desc = desc
        self.state = state


    def __repr__(self): #metodo que devuelve una representacion en cadena de la clase
        return f'<Todo: {self.title}>'  #devuelve el titulo de la tarea