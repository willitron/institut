from flask import Blueprint, render_template, request, redirect, url_for
from models.paralelo_model import db, Paralelo
from models.carrera_model import Carrera  # Asegúrate de tener estos modelos definidos
from controllers.auth_controller import login_required, roles_required

paralelo_dp = Blueprint('paralelo', __name__, url_prefix='/paralelos')

@paralelo_dp.route('/')
def index():
    paralelos = Paralelo.query.all()
    return render_template('paralelos/index.html', paralelos=paralelos)

@paralelo_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    carreras = Carrera.query.all()
    if request.method == 'POST':
        nombre = request.form['nombre_paralelo']
        id_carrera = int(request.form['id_carrera'])
        nuevo = Paralelo(nombre_paralelo=nombre, id_carrera=id_carrera)
        db.session.add(nuevo)
        db.session.commit()
        return redirect(url_for('paralelo.index'))
    # en create no necesitas buscar un paralelo existente
    return render_template('paralelos/create.html', carreras=carreras)

@paralelo_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    paralelo = Paralelo.query.get_or_404(id)
    carreras = Carrera.query.all()
    if request.method == 'POST':
        paralelo.nombre_paralelo = request.form['nombre_paralelo']
        paralelo.id_carrera = int(request.form['id_carrera'])
        db.session.commit()
        return redirect(url_for('paralelo.index'))
    return render_template('paralelos/edit.html', paralelo=paralelo, carreras=carreras)

@paralelo_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    paralelo = Paralelo.query.get_or_404(id)
    db.session.delete(paralelo)
    db.session.commit()
    return redirect(url_for('paralelo.index'))
