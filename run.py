from flask import Flask, render_template, redirect, url_for, flash, session, request
from database import db
from datetime import timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'tu-clave-secreta-muy-segura-cambiar-en-produccion')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instituto.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=2)

db.init_app(app)

# Importar controladores
from controllers.auth_controller import auth_bp
from controllers.usuario_controller import usuario_dp
from controllers.rol_controller import rol_dp
from controllers.estudiante_controller import estudiante_dp
from controllers.docente_controller import docente_dp
from controllers.carrera_controller import carrera_dp
from controllers.materia_controller import materia_dp
from controllers.gestion_controller import gestion_dp
from controllers.paralelo_controller import paralelo_dp
from controllers.oferta_controller import oferta_dp
from controllers.inscripcion_controller import inscripcion_dp
from controllers.calificacion_controller import calificacion_dp
from controllers.reporte_controller import reporte_dp
from controllers.panel_controller import panel_dp
from controllers.permiso_controller import permiso_dp
from controllers.landing_controller import landing_bp

# Registrar blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(usuario_dp, url_prefix='/usuarios')
app.register_blueprint(rol_dp, url_prefix='/roles')
app.register_blueprint(estudiante_dp, url_prefix='/estudiantes')
app.register_blueprint(docente_dp, url_prefix='/docentes')
app.register_blueprint(carrera_dp, url_prefix='/carreras')
app.register_blueprint(materia_dp, url_prefix='/materias')
app.register_blueprint(gestion_dp, url_prefix='/gestiones')
app.register_blueprint(paralelo_dp, url_prefix='/paralelos')
app.register_blueprint(oferta_dp, url_prefix='/ofertas')
app.register_blueprint(inscripcion_dp, url_prefix='/inscripciones')
app.register_blueprint(calificacion_dp, url_prefix='/calificaciones')
app.register_blueprint(reporte_dp, url_prefix='/reportes')
app.register_blueprint(panel_dp, url_prefix='/panel')
app.register_blueprint(permiso_dp, url_prefix='/permisos')
app.register_blueprint(landing_bp)



@app.route('/')
def index():
    if 'id_usuario' in session:   # 🔑 corregido
        return redirect(url_for('dashboard'))
    return redirect(url_for('auth.login'))

@app.route('/sistema')
def dashboard():
    if 'id_usuario' not in session:   # 🔑 corregido
        return redirect(url_for('auth.login'))
    
    from models.usuario_model import Usuario
    user = Usuario.get_by_id(session['id_usuario'])   # 🔑 corregido
    
    # Estadísticas básicas
    from models.estudiante_model import Estudiante
    from models.docente_model import Docente
    from models.materia_model import Materia
    from models.inscripcion_model import Inscripcion
    
    stats = {
        'estudiantes': Estudiante.query.count(),
        'docentes': Docente.query.count(),
        'materias': Materia.query.count(),
        'inscripciones': Inscripcion.query.count()
    }
    
    return render_template('dashboard.html', user=user, stats=stats)

@app.context_processor
def inject_user():
    if 'id_usuario' in session:   # 🔑 corregido
        from models.usuario_model import Usuario
        user = Usuario.get_by_id(session['id_usuario'])   # 🔑 corregido
        return {'current_user': user}
    return {'current_user': None}

with app.app_context():
    db.create_all()
    
    # Crear roles por defecto si no existen
    from models.rol_model import Rol
    if Rol.query.count() == 0:
        roles = [
            Rol(nombre_rol='Administrador'),
            Rol(nombre_rol='Docente'),
            Rol(nombre_rol='Estudiante')
        ]
        for rol in roles:
            rol.save()
        
        # Crear usuario admin por defecto
        from models.usuario_model import Usuario
        admin = Usuario(
            nombre='Admin',
            apellido='Sistema',
            correo='admin@instituto.edu',
            usuario='admin',
            contraseña='admin123',
            id_rol=1
        )
        admin.save()
        print("Usuario administrador creado: admin/admin123")

if __name__ == '__main__':
    app.run(debug=True)
