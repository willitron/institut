from flask import request, redirect, url_for, Blueprint
from models.calificacion_model import Calificacion
from models.inscripcion_model import Inscripcion
from views import calificacion_view
from controllers.auth_controller import login_required, roles_required

calificacion_dp = Blueprint('calificacion', __name__, url_prefix="/calificaciones")

@calificacion_dp.route("/")
def index():
    calificaciones = Calificacion.get_all()
    return calificacion_view.list(calificaciones)

@calificacion_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador', 'Docente')
def create():
    if request.method == 'POST':
        calificacion = Calificacion(
            id_inscripcion=int(request.form['id_inscripcion']),
            nota1=float(request.form['nota1']),
            nota2=float(request.form['nota2']),
            nota3=float(request.form['nota3']),
            estado_academico=request.form['estado_academico']
        )
        calificacion.save()
        return redirect(url_for('calificacion.index'))
    inscripciones = Inscripcion.get_all()
    return calificacion_view.create(inscripciones)

@calificacion_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador', 'Docente')
def edit(id):
    calificacion = Calificacion.get_by_id(id)
    if request.method == 'POST':
        calificacion.update(
            nota1=float(request.form['nota1']),
            nota2=float(request.form['nota2']),
            nota3=float(request.form['nota3']),
            estado_academico=request.form['estado_academico']
        )
        return redirect(url_for('calificacion.index'))
    inscripciones = Inscripcion.get_all()
    return calificacion_view.edit(calificacion, inscripciones)

@calificacion_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador', 'Docente')
def delete(id):
    calificacion = Calificacion.get_by_id(id)
    calificacion.delete()
    return redirect(url_for('calificacion.index'))
