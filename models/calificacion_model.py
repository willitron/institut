from database import db

class Calificacion(db.Model):
    __tablename__ = "calificaciones"

    id_calificacion = db.Column(db.Integer, primary_key=True)
    nota1 = db.Column(db.Float, nullable=False)
    nota2 = db.Column(db.Float, nullable=False)
    nota3 = db.Column(db.Float, nullable=False)
    estado_academico = db.Column(db.String(20), nullable=False)

    id_inscripcion = db.Column(db.Integer, db.ForeignKey("inscripciones.id_inscripcion"), nullable=False)
    inscripcion = db.relationship("Inscripcion", back_populates="calificacion", uselist=False)

    # 🔑 Calcula la nota final como propiedad
    @property
    def nota_final(self):
        return (self.nota1 or 0) + (self.nota2 or 0) + (self.nota3 or 0)

    def __init__(self, id_inscripcion, nota1, nota2, nota3, estado_academico):
        self.id_inscripcion = id_inscripcion
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.estado_academico = estado_academico

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Calificacion.query.all()

    @staticmethod
    def get_by_id(id_calificacion):
        return Calificacion.query.get(id_calificacion)

    def update(self, **kwargs):
        # Sólo actualizar atributos que correspondan a columnas de la tabla
        column_keys = set(self.__table__.columns.keys())
        for key, value in kwargs.items():
            if value is None:
                continue
            if key not in column_keys:
                # Evitar asignar propiedades calculadas (p.ej. nota_final) u otros atributos no persistentes
                continue
            setattr(self, key, value)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()
