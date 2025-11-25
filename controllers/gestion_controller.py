from flask import request, redirect, url_for, Blueprint
from models.gestion_model import GestionAcademica
from views import gestion_view
from controllers.auth_controller import login_required, roles_required

gestion_dp = Blueprint('gestion', __name__, url_prefix="/gestiones")

@gestion_dp.route("/")
def index():
    gestiones = GestionAcademica.get_all()
    return gestion_view.list(gestiones)

@gestion_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def create():
    if request.method == 'POST':
        gestion = GestionAcademica(
            nombre_gestion=request.form['nombre_gestion'],
            fecha_inicio=request.form['fecha_inicio'],
            fecha_fin=request.form['fecha_fin'],
            fecha_inicio_inscripcion=request.form['fecha_inicio_inscripcion'],
            fecha_fin_inscripcion=request.form['fecha_fin_inscripcion']
        )
        gestion.save()
        return redirect(url_for('gestion.index'))
    return gestion_view.create()

@gestion_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador')
def edit(id):
    gestion = GestionAcademica.get_by_id(id)
    if request.method == 'POST':
        gestion.update(
            nombre_gestion=request.form['nombre_gestion'],
            fecha_inicio=request.form['fecha_inicio'],
            fecha_fin=request.form['fecha_fin'],
            fecha_inicio_inscripcion=request.form['fecha_inicio_inscripcion'],
            fecha_fin_inscripcion=request.form['fecha_fin_inscripcion']
        )
        return redirect(url_for('gestion.index'))
    return gestion_view.edit(gestion)

@gestion_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador')
def delete(id):
    gestion = GestionAcademica.get_by_id(id)
    gestion.delete()
    return redirect(url_for('gestion.index'))
