from run import app
from models.usuario_model import Usuario
from models.rol_model import Rol


def ensure_student(username='estudiante1', password='estudiante123', correo=None, nombre='Est', apellido='udiante'):
    correo = correo or f"{username}@example.com"
    with app.app_context():
        rol = Rol.query.filter_by(nombre_rol='Estudiante').first()
        if not rol:
            rol = Rol(nombre_rol='Estudiante')
            rol.save()
            print('Rol Estudiante creado')

        existing = Usuario.get_by_username(username)
        if existing:
            print(f"Usuario '{username}' ya existe (id={existing.id_usuario}).")
            return existing

        user = Usuario(
            nombre=nombre,
            apellido=apellido,
            correo=correo,
            usuario=username,
            contraseña=password,
            id_rol=rol.id_rol
        )
        user.save()
        print(f"Usuario estudiante creado: {username} / {password}")
        return user


if __name__ == '__main__':
    ensure_student()
