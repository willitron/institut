from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models.usuario_model import Usuario
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'id_usuario' not in session:
            flash('Debes iniciar sesión para acceder a esta página', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'id_usuario' not in session:
            flash('Debes iniciar sesión', 'warning')
            return redirect(url_for('auth.login'))
        
        user = Usuario.get_by_id(session['id_usuario'])
        if user.rol.nombre_rol != 'Administrador':
            flash('No tienes permisos para acceder a esta sección', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

def roles_required(*allowed_roles):
    """Decorator para permitir acceso solo a usuarios cuyo rol está en allowed_roles.
    Uso: @roles_required('Administrador','Docente')"""
    def wrapper(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if 'id_usuario' not in session:
                flash('Debes iniciar sesión', 'warning')
                return redirect(url_for('auth.login'))
            user = Usuario.get_by_id(session['id_usuario'])
            if user is None or user.rol.nombre_rol not in allowed_roles:
                flash('No tienes permisos para acceder a esta sección', 'danger')
                return redirect(url_for('dashboard'))
            return f(*args, **kwargs)
        return decorated
    return wrapper

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if 'id_usuario' in session:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('usuario')
        password = request.form.get('contraseña')
        
        user = Usuario.get_by_username(username)
        
        if user and user.verify_password(password):
            if not user.activo:
                flash('Tu cuenta está desactivada. Contacta al administrador.', 'danger')
                return redirect(url_for('auth.login'))
            
            # 🔑 Guardamos datos en sesión
            session['id_usuario'] = user.id_usuario
            session['username'] = user.usuario
            session['rol'] = user.rol.nombre_rol
            session.permanent = True
            
            flash(f'Bienvenido {user.nombre_completo}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'danger')
    
    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('Sesión cerrada exitosamente', 'info')
    return redirect(url_for('auth.login'))
