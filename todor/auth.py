from flask import (
    Blueprint, render_template, request, redirect, flash, url_for, session, g
    ) # Importar las funciones necesarias de Flask
 
from werkzeug.security import generate_password_hash, check_password_hash # Importar funciones de seguridad

from .models import User # Importar modelos si es necesario
from todor import db # Importar la instancia de la base de datos

#estas serian como las rutas para las vistas de la aplicacion
# en este caso las rutas son para el registro y el login de los usuarios

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/register', methods = ('GET', 'POST')) # Ruta para el registro de usuarios
def register():
    if request.method == 'POST': # Si se envía el formulario de registro
        username = request.form['username'] # Obtener el nombre de usuario del formulario
        password = request.form['password'] # Obtener la contraseña del formulario

        user = User(username, generate_password_hash(password)) # Crear una nueva instancia de User con el nombre de usuario y la contraseña hasheada

        error = None # Variable para almacenar errores

        user_name = User.query.filter_by(username = username).first() # Verificar si el nombre de usuario ya existe
        if user_name == None: # Si el nombre de usuario no existe
            db.session.add(user) # Agregar el nuevo usuario a la sesión de la base de datos
            db.session.commit() # Confirmar los cambios en la base de datos
            return redirect(url_for('auth.login')) # Redirigir al usuario a la página de inicio de sesión
        else: # Si el nombre de usuario ya existe
            error = f'el suario {username} ya existe' # Establecer un mensaje de error

        flash(error) # Mostrar el mensaje de error al usuario
    return render_template('auth/register.html') # Renderizar la plantilla de registro


@bp.route('/login', methods = ('GET', 'POST')) # Ruta para el inicio de sesión de usuarios
def login():
    if request.method == 'POST': # Si se envía el formulario de registro
        username = request.form['username'] # Obtener el nombre de usuario del formulario
        password = request.form['password'] # Obtener la contraseña del formulario

        error = None # Variable para almacenar errores

        #validacion de datos
        user = User.query.filter_by(username = username).first() # Verificar si el nombre de usuario ya existe

        if user == None: # Si el nombre de usuario no existe
            error = f'el suario {username} no existe' # Si el nombre de usuario no existe
        elif not check_password_hash(user.password, password): # Verificar si la contraseña es correcta
            error = 'Contraseña incorrecta'

        #inicio de sesion
        if error == None: # Si no hay errores
            session.clear() # Limpiar la sesión actual
            session['user_id'] = user.id # Almacenar el ID del usuario en la sesión
            return redirect(url_for('todo.index')) # Redirigir al usuario a la página principal de tareas
             

        flash(error) # Mostrar el mensaje de error al usuario
    return render_template('auth/login.html')

# Ruta para cerrar sesión de usuarios
@bp.before_app_request # Decorador para ejecutar la función antes de cada solicitud de la aplicación
def load_logged_in_user():
    user_id = session.get('user_id') # Obtener el ID del usuario de la sesión
    if user_id is None: # Si no hay un usuario conectado
        g.user = None # Establecer g.user como None
    else: # Si hay un usuario conectado
        g.user = User.query.get_or_404(user_id) # Obtener el usuario de la base de datos por su ID

# Ruta para cerrar sesión de usuarios
@bp.route('/logout') # Decorador para la ruta de cierre de sesión
def logout():
    session.clear() # Limpiar la sesión actual
    return redirect(url_for('index')) # Redirigir al usuario a la página de inicio de sesión

# Decorador para proteger las rutas que requieren autenticación
import functools # Importar el módulo functools

 # Decorador para ejecutar la función antes de cada solicitud de la aplicación
def login_required(view): # Definir el decorador
    @functools.wraps(view) # Mantener la firma original de la función decorada
    def wrapped_view(**kwargs): # Definir la función envolvente
        if g.user is None: # Si no hay un usuario conectado
            return redirect(url_for('auth.login')) # Redirigir al usuario a la página de inicio de sesión
        return view(**kwargs) # Llamar a la función original con los argumentos proporcionados
    return wrapped_view
# Este decorador se puede aplicar a las rutas que requieren autenticación para protegerlas de accesos no autorizados.