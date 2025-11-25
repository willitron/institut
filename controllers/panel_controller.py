from flask import request, redirect, url_for, Blueprint
from models.panel_model import PanelInformativo
from views import panel_view
from datetime import datetime
from controllers.auth_controller import login_required, roles_required

panel_dp = Blueprint('panel', __name__, url_prefix="/panel")

@panel_dp.route("/")
def index():
    paneles = PanelInformativo.get_all()
    return panel_view.list(paneles)

@panel_dp.route("/create", methods=['GET','POST'])
@login_required
@roles_required('Administrador', 'Docente')
def create():
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_publicacion'], '%Y-%m-%d')
        panel = PanelInformativo(
            titulo=request.form['titulo'],
            contenido=request.form['contenido'],
            fecha_publicacion=fecha,
            visible=True if request.form.get('visible') == 'True' else False
        )
        panel.save()
        return redirect(url_for('panel.index'))
    return panel_view.create()

@panel_dp.route("/edit/<int:id>", methods=['GET','POST'])
@login_required
@roles_required('Administrador', 'Docente')
def edit(id):
    panel = PanelInformativo.get_by_id(id)
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha_publicacion'], '%Y-%m-%d')
        panel.update(
            titulo=request.form['titulo'],
            contenido=request.form['contenido'],
            fecha_publicacion=fecha,
            visible=True if request.form.get('visible') == 'True' else False
        )
        return redirect(url_for('panel.index'))
    return panel_view.edit(panel)

@panel_dp.route("/delete/<int:id>")
@login_required
@roles_required('Administrador', 'Docente')
def delete(id):
    panel = PanelInformativo.get_by_id(id)
    panel.delete()
    return redirect(url_for('panel.index'))
