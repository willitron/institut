from flask import request, redirect, url_for, Blueprint
from models.oferta_model import Oferta
from models.materia_model import Materia
from models.docente_model import Docente
from models.paralelo_model import Paralelo
from models.gestion_model import GestionAcademica
from views import oferta_view
from controllers.auth_controller import login_required, roles_required

oferta_dp = Blueprint('oferta', __name__, url_prefix="/ofertas")

@oferta_dp.route("/")
def index():
    ofertas = Oferta.get_all()
    return oferta_view.list(ofertas)

@oferta_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        oferta = Oferta(
            id_materia=int(request.form['id_materia']),
            id_docente=int(request.form['id_docente']),
            id_paralelo=int(request.form['id_paralelo']),
            id_gestion=int(request.form['id_gestion'])
        )
        oferta.save()
        return redirect(url_for('oferta.index'))
    materias = Materia.get_all()
    docentes = Docente.get_all()
    paralelos = Paralelo.get_all()
    gestiones = GestionAcademica.get_all()
    return oferta_view.create(materias, docentes, paralelos, gestiones)

@oferta_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    oferta = Oferta.get_by_id(id)
    if request.method == 'POST':
        oferta.update(
            id_materia=int(request.form['id_materia']),
            id_docente=int(request.form['id_docente']),
            id_paralelo=int(request.form['id_paralelo']),
            id_gestion=int(request.form['id_gestion'])
        )
        return redirect(url_for('oferta.index'))
    materias = Materia.get_all()
    docentes = Docente.get_all()
    paralelos = Paralelo.get_all()
    gestiones = GestionAcademica.get_all()
    return oferta_view.edit(oferta, materias, docentes, paralelos, gestiones)

@oferta_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    oferta = Oferta.get_by_id(id)
    oferta.delete()
    return redirect(url_for('oferta.index'))
