from flask import request, redirect, url_for, Blueprint
from models.rol_model import Rol
from views import rol_view
from controllers.auth_controller import login_required, roles_required

rol_dp = Blueprint('rol', __name__, url_prefix="/roles")

@rol_dp.route("/")
def index():
    roles = Rol.get_all()
    return rol_view.list(roles)

@rol_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        nombre_rol = request.form['nombre_rol']
        rol = Rol(nombre_rol)
        rol.save()
        return redirect(url_for('rol.index'))
    return rol_view.create()

@rol_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    rol = Rol.get_by_id(id)
    if request.method == 'POST':
        nombre_rol = request.form['nombre_rol']
        rol.update(nombre_rol=nombre_rol)
        return redirect(url_for('rol.index'))
    return rol_view.edit(rol)

@rol_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    rol = Rol.get_by_id(id)
    rol.delete()
    return redirect(url_for('rol.index'))
