from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int (user_id))

class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    codigo = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, default=False)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    genero = db.Column(db.String(20), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)
    session_token = db.Column(db.String(64), nullable=True)
    rol = db.Column(db.String(20), default='alumno')

    registros = db.relationship('RegistroHoras', backref = 'estudiante', lazy = True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    

class RegistroHoras(db.Model):
    __tablename__ = 'registro_horas'
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable = False)
    
    nombre_actividad = db.Column(db.String(150), nullable = False)
    horas_solicitadas = db.Column(db.Integer, nullable = False)

    descripcion_alumno = db.Column(db.Text, nullable=True)

    archivo_nombre_seguro = db.Column(db.String(255), nullable= False)
    archivo_nombre_original = db.Column(db.String(255), nullable = False)

    estado = db.Column(db.String(20), default = 'pendiente')
    comentario_admin = db.Column(db.Text, nullable = True)

    fecha_solicitud = db.Column(db.DateTime, default = datetime.utcnow)
    fecha_revision = db.Column(db.DateTime, nullable = True)

    
