from flask import request, redirect, url_for, Blueprint
from models.carrera_model import Carrera
from views import carrera_view
from controllers.auth_controller import login_required, roles_required

carrera_dp = Blueprint('carrera', __name__, url_prefix="/carreras")

@carrera_dp.route("/")
def index():
    carreras = Carrera.get_all()
    return carrera_view.list(carreras)

@carrera_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        carrera = Carrera(
            nombre_carrera=request.form['nombre_carrera'],
            descripcion=request.form['descripcion']
        )
        carrera.save()
        return redirect(url_for('carrera.index'))
    return carrera_view.create()

@carrera_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    carrera = Carrera.get_by_id(id)
    if request.method == 'POST':
        carrera.update(
            nombre_carrera=request.form['nombre_carrera'],
            descripcion=request.form['descripcion']
        )
        return redirect(url_for('carrera.index'))
    return carrera_view.edit(carrera)

@carrera_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    carrera = Carrera.get_by_id(id)
    carrera.delete()
    return redirect(url_for('carrera.index'))
