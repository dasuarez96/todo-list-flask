from flask import Blueprint, render_template, request, redirect, url_for, g # Importar las funciones necesarias de Flask 

from todor.auth import login_required # Importar la función para cargar el usuario conectado 


from .models import Todo, User # Importar modelos si es necesario
from todor import db # Importar la instancia de la base de datos

#estes serian como las rutas para las vistas de la aplicacion
# en este caso las rutas son para las tareas de la aplicacion


bp = Blueprint('todo', __name__, url_prefix='/todo') # Crear un Blueprint llamado 'todo' con un prefijo de URL '/todo'

# en este caso las rutas son para las lista
@bp.route('/list') # Ruta para la lista de tareas
@login_required # Decorador para verificar si el usuario está conectado
def index():
    todos = Todo.query.all() # Obtener todas las tareas de la base de datos
    return render_template ('todo/index.html', todos = todos) # Renderizar la plantilla de la lista de tareas con retunr render_template


@bp.route('/create', methods=['GET', 'POST']) # Ruta para crear una nueva tarea con el método POST que ayuda a enviar datos al servidor y get es para obtener datos del servidor
@login_required # Decorador para verificar si el usuario está conectado
def create():
    if request.method == 'POST': # Si se envía el formulario de creación
        title = request.form['title'] # Obtener el título de la tarea del formulario
        desc = request.form['desc'] # Obtener la descripción de la tarea del formulario

        todo = Todo(g.user.id, title, desc) # Crear una nueva instancia de Todo con el título, la descripción y el ID del usuario conectado

        db.session.add(todo) # Agregar la nueva tarea a la sesión de la base de datos
        db.session.commit() # Confirmar los cambios en la base de datos
        return redirect(url_for('todo.index')) # Redirigir al usuario a la página de la lista de tareas
    return render_template('todo/create.html') # Renderizar la plantilla para crear una nueva tarea


def  get_todo(id): # Función para obtener una tarea específica por su ID
    todo = Todo.query.get_or_404(id) # Obtener una tarea específica por su ID o devolver un error 404 si no se encuentra
    return todo # Retornar la tarea encontrada


@bp.route('/update/<int:id>', methods = ('GET', 'POST')) # Ruta para actualizar una tarea existente
@login_required # Decorador para verificar si el usuario está conectado
def update(id):

    todo = get_todo(id) # Obtener la tarea a actualizar usando la función get_todo

    if request.method == 'POST': # Si se envía el formulario de creación
        todo.title = request.form['title']  # Actualizar el título de la tarea con el valor del formulario
        todo.desc = request.form['desc']  # Actualizar la descripción de la tarea con el valor del formulario
        todo.state = True if request.form.get('state') == 'on' else False  # Actualizar el estado de la tarea según el valor del formulario

        db.session.commit()  # Confirmar los cambios en la base de datos
        return redirect(url_for('todo.index')) # Redirigir al usuario a la página de la lista de tareas
    return render_template('todo/update.html', todo = todo) # Renderizar la plantilla para actualizar una tarea existente con la tarea encontrada


@bp.route('/delete/<int:id>') # Ruta para actualizar una tarea existente
@login_required # Decorador para verificar si el usuario está conectado
def delete(id):
    todo = get_todo(id) # Obtener la tarea a eliminar usando la función get_todo
    db.session.delete(todo) # Eliminar la tarea de la sesión de la base de datos
    db.session.commit() # Confirmar los cambios en la base de datos
    return redirect(url_for('todo.index')) # Redirigir al usuario a la página de la lista de tareas