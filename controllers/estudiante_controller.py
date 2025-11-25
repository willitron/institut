from flask import request, redirect, url_for, Blueprint
from models.estudiante_model import Estudiante
from models.usuario_model import Usuario
from views import estudiante_view
from controllers.auth_controller import login_required, roles_required

estudiante_dp = Blueprint('estudiante', __name__, url_prefix="/estudiantes")

@estudiante_dp.route("/")
def index():
    estudiantes = Estudiante.get_all()
    return estudiante_view.list(estudiantes)

@estudiante_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        estudiante = Estudiante(
            ci=request.form['ci'],
            direccion=request.form['direccion'],
            telefono=request.form['telefono'],
            correo=request.form['correo'],
            id_usuario=int(request.form['id_usuario'])
        )
        estudiante.save()
        return redirect(url_for('estudiante.index'))
    usuarios = Usuario.get_all()
    return estudiante_view.create(usuarios)

@estudiante_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    estudiante = Estudiante.get_by_id(id)
    if request.method == 'POST':
        estudiante.update(
            direccion=request.form['direccion'],
            telefono=request.form['telefono'],
            correo=request.form['correo']
        )
        return redirect(url_for('estudiante.index'))
    usuarios = Usuario.get_all()
    return estudiante_view.edit(estudiante, usuarios)

@estudiante_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    estudiante = Estudiante.get_by_id(id)
    estudiante.delete()
    return redirect(url_for('estudiante.index'))
