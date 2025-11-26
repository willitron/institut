from flask import Blueprint, render_template, request, flash, redirect, url_for

# Blueprint llamado 'landing'
landing_bp = Blueprint('landing', __name__, template_folder='../templates/landing')


@landing_bp.route('/')
def index():
    """Página principal/inicio"""
    return render_template('landing/index.html')


@landing_bp.route('/about')
def about():
    """Página sobre nosotros"""
    return render_template('landing/about.html')


@landing_bp.route('/services')
def services():
    """Página de servicios"""
    return render_template('landing/services.html')


@landing_bp.route('/courses')
def courses():
    """Página cursos (landing)"""
    return render_template('landing/courses.html')


@landing_bp.route('/elements')
def elements():
    """Página elements (ejemplos/elementos)"""
    return render_template('landing/elements.html')


@landing_bp.route('/news')
def news():
    """Listado de noticias"""
    # Si más adelante quieres pasar noticias reales, consulta BD y pásalas al template
    return render_template('landing/news.html')


@landing_bp.route('/news/<int:post_id>')
def news_post(post_id):
    """Detalle de una noticia. post_id es entero"""
    # Ejemplo: cargar la noticia desde BD según post_id
    # noticia = get_news_by_id(post_id)
    # return render_template('landing/news_post.html', noticia=noticia)
    return render_template('landing/news_post.html', post_id=post_id)


@landing_bp.route('/teachers')
def teachers():
    """Página de profesores"""
    return render_template('landing/teachers.html')


@landing_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    """Página de contacto con formulario"""
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        mensaje = request.form.get('mensaje')

        # Aquí puedes guardar en BD o enviar email
        flash('¡Gracias por contactarnos! Te responderemos pronto.', 'success')
        # redirige a la misma ruta del blueprint
        return redirect(url_for('landing.contact'))

    return render_template('landing/contact.html')


@landing_bp.route('/galeria')
def galeria():
    """Página de galería"""
    return render_template('landing/galeria.html')
