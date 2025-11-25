import os
import re
from flask import request, redirect, url_for, Blueprint, flash, current_app, render_template, session
from controllers.auth_controller import login_required, roles_required
from models.reporte_model import Reporte
from models.usuario_model import Usuario
from models.inscripcion_model import Inscripcion   # 🔑 Importamos inscripciones
from datetime import datetime
from reportlab.pdfgen import canvas
import xlsxwriter

reporte_dp = Blueprint('reporte', __name__, url_prefix="/reportes")

# 🔑 Inicialización: asegurar carpeta static/uploads al cargar el blueprint
def init_upload_folder(app):
    upload_folder = os.path.join(app.root_path, "static", "uploads")
    os.makedirs(upload_folder, exist_ok=True)
    print("Carpeta de subida asegurada en:", upload_folder)

@reporte_dp.record_once
def on_load(state):
    app = state.app
    init_upload_folder(app)

@reporte_dp.route("/")
def index():
    id_usuario = session.get('id_usuario')
    if not id_usuario:
        flash("Debe iniciar sesión para ver sus reportes.", "warning")
        return redirect(url_for('auth.login'))

    # Solo mostrar reportes del usuario autenticado
    reportes = Reporte.query.filter_by(id_usuario=id_usuario).order_by(Reporte.fecha_reporte.desc()).all()
    return render_template("reportes/index.html", reportes=reportes)

@reporte_dp.route("/create", methods=['GET', 'POST'])
@reporte_dp.route("/create", methods=['GET', 'POST'])
@login_required
@roles_required('Administrador', 'Docente')
def create():
    id_usuario = session.get('id_usuario')
    if not id_usuario:
        flash("Debe iniciar sesión para generar reportes.", "warning")
        return redirect(url_for('auth.login'))

    usuario = Usuario.get_by_id(id_usuario)

    if request.method == 'POST':
        fecha = datetime.now()
        tipo_reporte = request.form['tipo_reporte']
        descripcion = request.form.get('descripcion')

        upload_folder = os.path.join(current_app.root_path, "static", "uploads")

        timestamp = fecha.strftime('%Y%m%d_%H%M%S')
        safe_name = re.sub(r'[^A-Za-z0-9_-]', '_', usuario.nombre)
        base_filename = f"{tipo_reporte}_{safe_name}_{timestamp}"

        # === Obtener inscripciones del estudiante ===
        inscripciones = Inscripcion.query.filter_by(id_estudiante=usuario.estudiante.id_estudiante).all()

        # === Generar PDF ===
        pdf_filename = f"{base_filename}.pdf"
        pdf_path = os.path.join(upload_folder, pdf_filename)
        try:
            c = canvas.Canvas(pdf_path)
            c.drawString(100, 750, f"Reporte: {tipo_reporte}")
            c.drawString(100, 730, f"Fecha: {fecha.strftime('%Y-%m-%d %H:%M')}")
            c.drawString(100, 710, f"Estudiante: {usuario.nombre}")
            if descripcion:
                c.drawString(100, 690, f"Descripción: {descripcion}")

            y = 660
            if tipo_reporte == "inscripciones":
                c.drawString(100, y, "Materias inscritas:")
                y -= 20
                for ins in inscripciones:
                    materia = f"{ins.oferta.materia.sigla} - {ins.oferta.materia.nombre_materia}"
                    gestion = ins.oferta.gestion.nombre_gestion
                    c.drawString(100, y, f"{materia} ({gestion})")
                    y -= 20

            elif tipo_reporte == "notas":
                c.drawString(100, y, "Notas por materia:")
                y -= 20
                for ins in inscripciones:
                    materia = f"{ins.oferta.materia.sigla} - {ins.oferta.materia.nombre_materia}"
                    gestion = ins.oferta.gestion.nombre_gestion
                    cal = ins.calificacion
                    if cal:
                        notas = f"N1: {cal.nota1}, N2: {cal.nota2}, N3: {cal.nota3}, Final: {cal.nota_final}"
                        estado = cal.estado_academico
                        c.drawString(100, y, f"{materia} ({gestion}) - {estado} | {notas}")
                    else:
                        c.drawString(100, y, f"{materia} ({gestion}) - Sin calificación")
                    y -= 20

            c.save()
        except Exception as e:
            print("❌ Error al generar PDF:", e)

        # === Generar Excel ===
        excel_filename = f"{base_filename}.xlsx"
        excel_path = os.path.join(upload_folder, excel_filename)
        try:
            workbook = xlsxwriter.Workbook(excel_path)
            worksheet = workbook.add_worksheet()
            worksheet.write("A1", "Reporte")
            worksheet.write("B1", tipo_reporte)
            worksheet.write("A2", "Fecha")
            worksheet.write("B2", fecha.strftime('%Y-%m-%d %H:%M'))
            worksheet.write("A3", "Estudiante")
            worksheet.write("B3", usuario.nombre)
            worksheet.write("A4", "Descripción")
            worksheet.write("B4", descripcion if descripcion else "")

            if tipo_reporte == "inscripciones":
                worksheet.write("A5", "Materia")
                worksheet.write("B5", "Sigla")
                worksheet.write("C5", "Gestión")
                row = 5
                for ins in inscripciones:
                    worksheet.write(row, 0, ins.oferta.materia.nombre_materia)
                    worksheet.write(row, 1, ins.oferta.materia.sigla)
                    worksheet.write(row, 2, ins.oferta.gestion.nombre_gestion)
                    row += 1

            elif tipo_reporte == "notas":
                worksheet.write("A5", "Materia")
                worksheet.write("B5", "Sigla")
                worksheet.write("C5", "Gestión")
                worksheet.write("D5", "Nota1")
                worksheet.write("E5", "Nota2")
                worksheet.write("F5", "Nota3")
                worksheet.write("G5", "Final")
                worksheet.write("H5", "Estado")
                row = 5
                for ins in inscripciones:
                    cal = ins.calificacion
                    worksheet.write(row, 0, ins.oferta.materia.nombre_materia)
                    worksheet.write(row, 1, ins.oferta.materia.sigla)
                    worksheet.write(row, 2, ins.oferta.gestion.nombre_gestion)
                    if cal:
                        worksheet.write(row, 3, cal.nota1)
                        worksheet.write(row, 4, cal.nota2)
                        worksheet.write(row, 5, cal.nota3)
                        worksheet.write(row, 6, cal.nota_final)
                        worksheet.write(row, 7, cal.estado_academico)
                    else:
                        worksheet.write(row, 7, "Sin calificación")
                    row += 1

            workbook.close()
        except Exception as e:
            print("❌ Error al generar Excel:", e)

        # === Registrar en BD ===
        reporte = Reporte(
            tipo_reporte=tipo_reporte,
            fecha_reporte=fecha,
            id_usuario=id_usuario,
            descripcion=descripcion,
            archivo_pdf=pdf_filename,
            archivo_excel=excel_filename
        )
        reporte.save()

        flash("Reporte generado correctamente.", "success")
        return redirect(url_for('reporte.index'))

    return render_template("reportes/create.html",
                           usuario_actual=usuario,
                           current_date=datetime.now().strftime("%Y-%m-%d %H:%M"))


@reporte_dp.route("/edit/<int:id_reporte>", methods=['GET', 'POST'])
@login_required
@roles_required('Administrador', 'Docente')
def edit(id_reporte):
    id_usuario = session.get('id_usuario')
    if not id_usuario:
        flash("Debe iniciar sesión.", "warning")
        return redirect(url_for('auth.login'))

    reporte = Reporte.get_by_id(id_reporte)
    if not reporte or reporte.id_usuario != id_usuario:
        flash("No tienes permiso para editar este reporte.", "danger")
        return redirect(url_for('reporte.index'))

    usuario = Usuario.get_by_id(id_usuario)

    if request.method == 'POST':
        fecha = datetime.now()
        tipo_reporte = request.form['tipo_reporte']
        descripcion = request.form.get('descripcion')

        upload_folder = os.path.join(current_app.root_path, "static", "uploads")

        timestamp = fecha.strftime('%Y%m%d_%H%M%S')
        safe_name = re.sub(r'[^A-Za-z0-9_-]', '_', usuario.nombre)
        base_filename = f"{tipo_reporte}_{safe_name}_{timestamp}"

        # === Obtener inscripciones del estudiante ===
        inscripciones = Inscripcion.query.filter_by(id_estudiante=usuario.estudiante.id_estudiante).all()


        # === Regenerar PDF ===
        pdf_filename = f"{base_filename}.pdf"
        pdf_path = os.path.join(upload_folder, pdf_filename)
        try:
            c = canvas.Canvas(pdf_path)
            c.drawString(100, 750, f"Reporte: {tipo_reporte}")
            c.drawString(100, 730, f"Fecha: {fecha.strftime('%Y-%m-%d %H:%M')}")
            c.drawString(100, 710, f"Estudiante: {usuario.nombre}")
            if descripcion:
                c.drawString(100, 690, f"Descripción: {descripcion}")

            y = 660
            if tipo_reporte == "inscripciones":
                c.drawString(100, y, "Materias inscritas:")
                y -= 20
                for ins in inscripciones:
                    materia = f"{ins.oferta.materia.sigla} - {ins.oferta.materia.nombre_materia}"
                    gestion = ins.oferta.gestion.nombre_gestion
                    c.drawString(100, y, f"{materia} ({gestion})")
                    y -= 20

            elif tipo_reporte == "notas":
                c.drawString(100, y, "Notas por materia:")
                y -= 20
                for ins in inscripciones:
                    materia = f"{ins.oferta.materia.sigla} - {ins.oferta.materia.nombre_materia}"
                    gestion = ins.oferta.gestion.nombre_gestion
                    cal = ins.calificacion
                    if cal:
                        notas = f"N1: {cal.nota1}, N2: {cal.nota2}, N3: {cal.nota3}, Final: {cal.nota_final}"
                        estado = cal.estado_academico
                        c.drawString(100, y, f"{materia} ({gestion}) - {estado} | {notas}")
                    else:
                        c.drawString(100, y, f"{materia} ({gestion}) - Sin calificación")
                    y -= 20

            c.save()
        except Exception as e:
            print("❌ Error al regenerar PDF:", e)

        # === Regenerar Excel ===
        excel_filename = f"{base_filename}.xlsx"
        excel_path = os.path.join(upload_folder, excel_filename)
        try:
            workbook = xlsxwriter.Workbook(excel_path)
            worksheet = workbook.add_worksheet()
            worksheet.write("A1", "Reporte")
            worksheet.write("B1", tipo_reporte)
            worksheet.write("A2", "Fecha")
            worksheet.write("B2", fecha.strftime('%Y-%m-%d %H:%M'))
            worksheet.write("A3", "Estudiante")
            worksheet.write("B3", usuario.nombre)
            worksheet.write("A4", "Descripción")
            worksheet.write("B4", descripcion if descripcion else "")

            if tipo_reporte == "inscripciones":
                worksheet.write("A5", "Materia")
                worksheet.write("B5", "Sigla")
                worksheet.write("C5", "Gestión")
                row = 5
                for ins in inscripciones:
                    worksheet.write(row, 0, ins.oferta.materia.nombre_materia)
                    worksheet.write(row, 1, ins.oferta.materia.sigla)
                    worksheet.write(row, 2, ins.oferta.gestion.nombre_gestion)
                    row += 1

            elif tipo_reporte == "notas":
                worksheet.write("A5", "Materia")
                worksheet.write("B5", "Sigla")
                worksheet.write("C5", "Gestión")
                worksheet.write("D5", "Nota1")
                worksheet.write("E5", "Nota2")
                worksheet.write("F5", "Nota3")
                worksheet.write("G5", "Final")
                worksheet.write("H5", "Estado")
                row = 5
                for ins in inscripciones:
                    cal = ins.calificacion
                    worksheet.write(row, 0, ins.oferta.materia.nombre_materia)
                    worksheet.write(row, 1, ins.oferta.materia.sigla)
                    worksheet.write(row, 2, ins.oferta.gestion.nombre_gestion)
                    if cal:
                        worksheet.write(row, 3, cal.nota1)
                        worksheet.write(row, 4, cal.nota2)
                        worksheet.write(row, 5, cal.nota3)
                        worksheet.write(row, 6, cal.nota_final)
                        worksheet.write(row, 7, cal.estado_academico)
                    else:
                        worksheet.write(row, 7, "Sin calificación")
                    row += 1

            workbook.close()
        except Exception as e:
            print("❌ Error al regenerar Excel:", e)

        # === Actualizar reporte en BD ===
        reporte.update(
            tipo_reporte=tipo_reporte,
            fecha_reporte=fecha,
            descripcion=descripcion,
            archivo_pdf=pdf_filename,
            archivo_excel=excel_filename
        )
        flash("Reporte actualizado correctamente.", "success")
        return redirect(url_for('reporte.index'))

    return render_template("reportes/edit.html",
                           reporte=reporte,
                           current_date=datetime.now().strftime("%Y-%m-%d %H:%M"))


@reporte_dp.route("/delete/<int:id_reporte>")
@login_required
@roles_required('Administrador', 'Docente')
def delete(id_reporte):
    id_usuario = session.get('id_usuario')
    if not id_usuario:
        flash("Debe iniciar sesión.", "warning")
        return redirect(url_for('auth.login'))

    reporte = Reporte.get_by_id(id_reporte)
    if not reporte or reporte.id_usuario != id_usuario:
        flash("No tienes permiso para eliminar este reporte.", "danger")
        return redirect(url_for('reporte.index'))

    reporte.delete()
    flash("Reporte eliminado.", "info")
    return redirect(url_for('reporte.index'))
