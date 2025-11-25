from flask import request, redirect, url_for, Blueprint
from models.permiso_model import Permiso
from models.rol_model import Rol
from views import permiso_view
from controllers.auth_controller import login_required, roles_required

permiso_dp = Blueprint('permiso', __name__, url_prefix="/permisos")

@permiso_dp.route("/")
def index():
    permisos = Permiso.get_all()
    return permiso_view.list(permisos)

@permiso_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        permiso = Permiso(
            id_rol=int(request.form['id_rol']),
            modulo=request.form['modulo'],
            puede_ver=True if request.form.get('puede_ver') == 'True' else False,
            puede_agregar=True if request.form.get('puede_agregar') == 'True' else False,
            puede_eliminar=True if request.form.get('puede_eliminar') == 'True' else False,
            puede_actualizar=True if request.form.get('puede_actualizar') == 'True' else False
        )
        permiso.save()
        return redirect(url_for('permiso.index'))
    roles = Rol.get_all()
    return permiso_view.create(roles)

@permiso_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    permiso = Permiso.get_by_id(id)
    if request.method == 'POST':
        permiso.update(
            modulo=request.form['modulo'],
            puede_ver=True if request.form.get('puede_ver') == 'True' else False,
            puede_agregar=True if request.form.get('puede_agregar') == 'True' else False,
            puede_eliminar=True if request.form.get('puede_eliminar') == 'True' else False,
            puede_actualizar=True if request.form.get('puede_actualizar') == 'True' else False
        )
        return redirect(url_for('permiso.index'))
    roles = Rol.get_all()
    return permiso_view.edit(permiso, roles)

@permiso_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    permiso = Permiso.get_by_id(id)
    permiso.delete()
    return redirect(url_for('permiso.index'))
