 # Importar la clase Flask y la función render_template del módulo flask

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

# Crear una instancia de la aplicación Flask

app = Flask(__name__)

# Configurar la base de datos utilizando SQLAlchemy y establecer la URI de la base de datos

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///datos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Definir un modelo de base de datos llamado Register con campos id, name y description

class Register(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200), nullable=False)

# Crear todas las tablas de la base de datos utilizando el contexto de la aplicación Flask

with app.app_context():
    db.create_all()

# Definir una ruta para la URL raíz ('/') y asociarla con una función que devuelve un mensaje

@app.route('/')
def index():
    return render_template('index.html')

# Definir una ruta para la URL '/db' que acepta solicitudes GET y asociarla con una función que maneja la lógica de búsqueda y renderiza una plantilla con los resultados

@app.route('/db', methods=['GET'])
def db_view():
    # Obtener el término de búsqueda de la consulta utilizando request.args.get('search')
    search_query = request.args.get('search')
    # Verificar si se ha proporcionado un término de búsqueda en la consulta
    if search_query:
        # Realizar una consulta para buscar Registers que contengan el término de búsqueda en el campo 'name'
        results = Register.query.filter(Register.name.contains(search_query)).all()
    else:
        # Obtener todos los Registers de la tabla Register utilizando SQLAlchemy
        results = Register.query.all()

    return render_template('db.html', results=results, search_query=search_query)

# Definir una ruta para la URL '/add' que acepta solicitudes POST y asociarla con una función que maneja la lógica de agregar nuevos registros a la base de datos

@app.route('/add', methods=['POST'])
def add_data():
    # Obtener los datos del formulario utilizando request.form.get('name') y request.form.get('description')
    nuevo_name = request.form.get('name')
    # Obtener la descripción del formulario utilizando request.form.get('description')
    nueva_desc = request.form.get('description')
    
    # Crear un nuevo objeto Register con los datos obtenidos del formulario, agregarlo a la sesión de la base de datos y confirmar los cambios
    nuevo_Register = Register(name=nuevo_name, description=nueva_desc)
    # Agregar el nuevo objeto Register a la sesión de la base de datos utilizando db.session.add() y confirmar los cambios utilizando db.session.commit()
    db.session.add(nuevo_Register)
    # Confirmar los cambios en la base de datos utilizando
    db.session.commit()
    # Redirigir al usuario a la vista de la base de datos utilizando redirect(url_for('db_view'))
    return redirect(url_for('db_view'))

# Definir una ruta para la URL '/edit/<int:id>' que acepta solicitudes POST y asociarla con una función que maneja la lógica de edición de registros existentes en la base de datos

@app.route('/edit/<int:id>', methods=['POST'])
def edit_data(id):
    # Buscar el Register por su ID utilizando Register.query.get_or_404(id), actualizar sus campos con los datos del formulario y confirmar los cambios en la base de datos
    Register = Register.query.get_or_404(id)
    # Actualizar los campos del Register con los datos obtenidos del formulario utilizando request.form.get('name') y request.form.get('description')
    Register.name = request.form.get('name')
    # Actualizar la descripción del Register con los datos obtenidos del formulario utilizando request.form.get('description')
    Register.description = request.form.get('description')
    # Confirmar los cambios en la base de datos utilizando db.session.commit()
    db.session.commit()
    # Redirigir al usuario a la vista de la base de datos utilizando redirect(url_for('db_view'))
    return redirect(url_for('db_view'))

# Definir una ruta para la URL '/delete/<int:id>' que acepta solicitudes GET y asociarla con una función que maneja la lógica de eliminación de registros existentes en la base de datos

@app.route('/delete/<int:id>')
def delete_data(id):
    # Buscar el Register por su ID utilizando Register.query.get_or_404(id), eliminarlo de la sesión de la base de datos y confirmar los cambios
    Register = Register.query.get_or_404(id)
    # Eliminar el Register de la sesión de la base de datos utilizando db.session.delete() y confirmar los cambios utilizando db.session.commit()
    db.session.delete(Register)
    # Confirmar los cambios en la base de datos utilizando
    db.session.commit()
    # Redirigir al usuario a la vista de la base de datos utilizando redirect(url_for('db_view'))
    return redirect(url_for('db_view'))

# Verificar si el script se está ejecutando directamente y, en ese caso, iniciar la aplicación Flask

if __name__ == '__main__':
    # Ejecutar la aplicación Flask en modo de depuración
    app.run(debug=True)