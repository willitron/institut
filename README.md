# Institut - Sistema de Gestión Académica

Sistema web basado en Flask para gestión de inscripciones, calificaciones, docentes y estudiantes con control de acceso por roles.

## Características

- **Control de acceso por roles**: Administrador, Docente, Estudiante
- **Gestión de estudiantes y docentes**: Crear, editar, eliminar
- **Inscripciones**: Registro de estudiantes en materias
- **Calificaciones**: Registro y modificación de notas
- **Reportes**: Generación de PDF y Excel
- **Panel informativo**: Docentes pueden publicar material

## Requisitos

- Python 3.8+
- pip
- Virtual environment (venv)

## Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/tu-usuario/institut.git
   cd institut
   ```

2. Crear entorno virtual:
   ```bash
   python -m venv venv
   ```

3. Activar entorno virtual (PowerShell - Windows):
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   O (Linux/Mac):
   ```bash
   source venv/bin/activate
   ```

4. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

5. Ejecutar la aplicación:
   ```bash
   python run.py
   ```

6. Abrir en navegador:
   ```
   http://127.0.0.1:5000/
   ```

## Credenciales por defecto

- **Usuario**: admin
- **Contraseña**: admin123
- **Rol**: Administrador

## Crear usuario estudiante

```bash
python scripts/create_student.py
```

Crea un usuario:
- **Usuario**: estudiante1
- **Contraseña**: estudiante123
- **Rol**: Estudiante

## Estructura del proyecto

```
institut/
├── controllers/      # Rutas y lógica de controladores
├── models/          # Modelos de base de datos
├── views/           # Funciones de vista (renderizado)
├── templates/       # Plantillas HTML
├── static/          # CSS, JS, imágenes
├── instance/        # Base de datos SQLite
├── scripts/         # Scripts de utilidad
├── database.py      # Configuración de base de datos
├── run.py          # Punto de entrada principal
└── requirements.txt # Dependencias Python
```

## Roles y permisos

### Administrador
- Crear/editar/eliminar: Estudiantes, Docentes, Carreras, Materias, Gestiones, etc.
- Ver reportes

### Docente
- Registrar y modificar notas (calificaciones)
- Ver estudiantes inscritos
- Generar reportes (PDF/Excel)
- Subir material (panel informativo)

### Estudiante
- Ver notas
- Consultar estado de inscripciones
- Descargar reportes

## Base de datos

La aplicación usa SQLite. El archivo `instance/instituto.db` se crea automáticamente al iniciar.

## Tecnologías

- **Backend**: Flask, Flask-SQLAlchemy
- **Base de datos**: SQLite
- **Frontend**: Bootstrap, HTML/CSS/JS
- **Reportes**: ReportLab (PDF), XlsxWriter (Excel)

## Autor

Vladi Huan

## Licencia

MIT
