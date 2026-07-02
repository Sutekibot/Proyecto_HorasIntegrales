from werkzeug.security import generate_password_hash, check_password_hash
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models import RegistroHoras, User
from datetime import datetime

revisor_bp = Blueprint('revisor', __name__)

@revisor_bp.route('/panel')
@login_required
def panel():
    if not current_user.is_admin:
        flash('Acceso denegado.', 'error')
        return redirect(url_for('student.panel'))
    
    alumnos_db = User.query.filter_by(is_admin=False).all()
    
    todos_los_alumnos = {}
    alumnos_pendientes = {}

    for alumno in alumnos_db:
        registros = RegistroHoras.query.filter_by(user_id=alumno.id).order_by(RegistroHoras.fecha_solicitud.desc()).all()
        horas_aprobadas = sum(r.horas_solicitadas for r in registros if r.estado == 'aprobado')
        
        datos_alumno = {
            'alumno': alumno,
            'constancias': registros,
            'total_horas_aprobadas': horas_aprobadas
        }

        todos_los_alumnos[alumno.id] = datos_alumno

        pendientes = [r for r in registros if r.estado == 'pendiente']
        if pendientes:
            alumnos_pendientes[alumno.id] = {
                'alumno': alumno,
                'constancias': pendientes,
                'total_horas': sum(r.horas_solicitadas for r in pendientes)
            }

    return render_template(
        'revisor.html', 
        alumnos_pendientes=alumnos_pendientes,
        todos_los_alumnos=todos_los_alumnos,
        total_pendientes=sum(len(d['constancias']) for d in alumnos_pendientes.values()),
        total_aprobadas=RegistroHoras.query.filter_by(estado='aprobado').count(),
        total_rechazadas=RegistroHoras.query.filter_by(estado='rechazado').count()
    )

@revisor_bp.route('/process_register/<int:registro_id>', methods=['POST'])
@login_required
def procesar_registro(registro_id):
    if not current_user.is_admin:
        return redirect(url_for('student.panel'))
    
    register = db.session.get(RegistroHoras, registro_id)
    
    if register:
        accion = request.form.get('accion')
        comentario = request.form.get('comentario_admin')

        register.comentario_admin = comentario
        register.fecha_revision = datetime.utcnow()

        if accion == 'aprobar':
            register.estado = 'aprobado'
            flash(f'Constancia aprobada correctamente.')
        elif accion == 'rechazar':
            register.estado = 'rechazado'
            flash(f'Constancia rechazada.', 'error')
            
        db.session.commit()
        
    return redirect(url_for('revisor.panel'))

@revisor_bp.route('/cambiar_password', methods=['POST'])
@login_required
def cambiar_password():
    if not current_user.is_admin:
        return redirect(url_for('student.panel'))

    password_actual = request.form.get('password_actual')
    password_nueva = request.form.get('password_nueva')
    password_confirmar = request.form.get('password_confirmar')

    if not check_password_hash(current_user.password_hash, password_actual):
        flash('La contraseña actual es incorrecta.', 'error')
        return redirect(url_for('revisor.panel'))

    if password_nueva != password_confirmar:
        flash('Las contraseñas nuevas no coinciden.', 'error')
        return redirect(url_for('revisor.panel'))
        
    current_user.password_hash = generate_password_hash(password_nueva)
    db.session.commit()
    
    flash('Contraseña actualizada con éxito.')
    return redirect(url_for('revisor.panel'))