import os
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from app import db
from app.models import RegistroHoras

estudiante_bp = Blueprint('student', __name__)

@estudiante_bp.route('/panel_student', methods=['GET', 'POST'])
@login_required
def panel():
    if current_user.is_admin:
        return redirect(url_for('revisor.panel')) 
    if request.method == 'POST':
        archivo = request.files.get('evidencia_pdf')

        if archivo and archivo.filename.lower().endswith('.pdf'):
            nombre_seguro = secure_filename(archivo.filename)

            ruta_carpeta = os.path.join('app', 'static', 'uploads')
            os.makedirs(ruta_carpeta, exist_ok=True)

            nombre_final = f"{current_user.id}_{nombre_seguro}"
            ruta_archivo = os.path.join(ruta_carpeta, nombre_final)
            archivo.save(ruta_archivo)
            
            actividad = request.form.get('nombre_actividad')
            horas = request.form.get('horas_solicitadas')
            descripcion = request.form.get('descripcion')

            nuevo_registro = RegistroHoras(
                user_id = current_user.id,
                nombre_actividad = actividad,
                horas_solicitadas = int(horas) if horas else 0,
                descripcion_alumno = descripcion, 
                archivo_nombre_seguro = nombre_final,
                archivo_nombre_original = archivo.filename
            )

            db.session.add(nuevo_registro)
            db.session.commit()

            flash('Constancia subida con éxito y lista para revisión')
            return redirect(url_for('student.panel'))
        else:
            flash('Por favor, asegúrate de subir un archivo en formato PDF.')
    
    mis_registros = RegistroHoras.query.filter_by(user_id=current_user.id).order_by(RegistroHoras.id.desc()).all()
    horas_aprobadas = sum(int(reg.horas_solicitadas) for reg in mis_registros if reg.estado == 'aprobado')
    horas_revision = sum(int(reg.horas_solicitadas) for reg in mis_registros if reg.estado == 'pendiente')
    META_HORAS = 64
    horas_restantes = max(0, META_HORAS - horas_aprobadas)
    if META_HORAS > 0:
        porcentaje = min(100, (horas_aprobadas / META_HORAS) * 100)
    else:
        porcentaje = 0
        
    porcentaje = int(round(porcentaje))
    return render_template('student.html', 
        registros=mis_registros,
        horas_aprobadas=horas_aprobadas,
        horas_revision=horas_revision,
        horas_restantes=horas_restantes,
        porcentaje=porcentaje)

@estudiante_bp.route('/eliminar_constancia/<int:id>', methods=['POST'])
@login_required
def eliminar_constancia(id):
    registro = RegistroHoras.query.get_or_404(id)

    if registro.user_id != current_user.id:
        flash('No tienes permiso para eliminar este archivo.', 'error')
        return redirect(url_for('student.panel'))

    if registro.estado == 'aprobado':
        flash('No puedes eliminar una constancia que ya ha sido aprobada.', 'error')
        return redirect(url_for('student.panel'))
    
    ruta_carpeta = os.path.join('app', 'static', 'uploads')
    ruta_archivo = os.path.join(ruta_carpeta, registro.archivo_nombre_seguro)

    if os.path.exists(ruta_archivo):
        os.remove(ruta_archivo)
    db.session.delete(registro)
    db.session.commit()
    flash('Constancia y archivo eliminados permanentemente.')
    return redirect(url_for('student.panel'))

@estudiante_bp.route('/cambiar_password', methods=['POST'])
@login_required
def cambiar_password():
    password_actual = request.form.get('password_actual')
    password_nueva = request.form.get('password_nueva')
    password_confirmar = request.form.get('password_confirmar')

    if not check_password_hash(current_user.password_hash, password_actual):
        flash('La contraseña actual es incorrecta.', 'error')
        return redirect(url_for('student.panel'))
    
    if password_nueva != password_confirmar:
        flash('Las contraseñas nuevas no coinciden.', 'error')
        return redirect(url_for('student.panel'))
        
    current_user.password_hash = generate_password_hash(password_nueva)
    db.session.commit()
    
    flash('Contraseña actualizada con éxito.')
    return redirect(url_for('student.panel'))