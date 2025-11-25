from flask import request, redirect, url_for, Blueprint
from models.usuario_model import Usuario
from models.rol_model import Rol
from views import usuario_view
from controllers.auth_controller import login_required, roles_required

usuario_dp = Blueprint('usuario', __name__, url_prefix="/usuarios")

@usuario_dp.route("/")
def index():
    usuarios = Usuario.get_all()
    return usuario_view.list(usuarios)

@usuario_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        usuario = Usuario(
            nombre=request.form['nombre'],
            apellido=request.form['apellido'],
            correo=request.form['correo'],
            usuario=request.form['usuario'],
            contraseña=request.form['contraseña'],
            id_rol=int(request.form['id_rol']),
            activo=True if request.form.get('activo') == 'True' else False
        )
        usuario.save()
        return redirect(url_for('usuario.index'))
    roles = Rol.get_all()
    return usuario_view.create(roles)

@usuario_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    usuario = Usuario.get_by_id(id)
    if request.method == 'POST':
        usuario.update(
            nombre=request.form['nombre'],
            apellido=request.form['apellido'],
            correo=request.form['correo'],
            usuario=request.form['usuario'],
            contraseña=request.form['contraseña'],
            id_rol=int(request.form['id_rol']),
            activo=True if request.form.get('activo') == 'True' else False
        )
        return redirect(url_for('usuario.index'))
    roles = Rol.get_all()
    return usuario_view.edit(usuario, roles)

@usuario_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    usuario = Usuario.get_by_id(id)
    usuario.delete()
    return redirect(url_for('usuario.index'))
