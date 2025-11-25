from flask import request, redirect, url_for, Blueprint
from models.docente_model import Docente
from models.usuario_model import Usuario
from views import docente_view
from controllers.auth_controller import login_required, roles_required

docente_dp = Blueprint('docente', __name__, url_prefix="/docentes")

@docente_dp.route("/")
def index():
    docentes = Docente.get_all()
    return docente_view.list(docentes)

@docente_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        docente = Docente(
            ci=request.form['ci'],
            direccion=request.form['direccion'],
            telefono=request.form['telefono'],
            correo=request.form['correo'],
            categoria_docente=request.form['categoria_docente'],
            id_usuario=int(request.form['id_usuario'])
        )
        docente.save()
        return redirect(url_for('docente.index'))
    usuarios = Usuario.get_all()
    return docente_view.create(usuarios)

@docente_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    docente = Docente.get_by_id(id)
    if request.method == 'POST':
        docente.update(
            direccion=request.form['direccion'],
            telefono=request.form['telefono'],
            correo=request.form['correo'],
            categoria_docente=request.form['categoria_docente']
        )
        return redirect(url_for('docente.index'))
    usuarios = Usuario.get_all()
    return docente_view.edit(docente, usuarios)

@docente_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    docente = Docente.get_by_id(id)
    docente.delete()
    return redirect(url_for('docente.index'))
