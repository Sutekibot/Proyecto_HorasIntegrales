import os
import re
import secrets
from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, request, flash, session
from flask_login import login_user, logout_user, current_user
from werkzeug.security import generate_password_hash
from app.models import User
from app import db

auth = Blueprint('auth', __name__)

@auth.before_app_request
def mantener_sesion():
    session.modified = True
    
    if current_user.is_authenticated:
        token_en_sesion = session.get('session_token')
        
        if token_en_sesion and token_en_sesion != current_user.session_token:
            logout_user()
            session.pop('session_token', None)
            flash('Tu sesión fue cerrada porque ingresaste desde otro dispositivo.')
            return redirect(url_for('auth.login'))

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('revisor.panel'))
        else:
            return redirect(url_for('student.panel'))
    
    if request.method == 'POST':
        codigo = request.form.get('codigo')
        password = request.form.get('password')
        recordar = True if request.form.get('remember') else False
        
        if not (codigo.isdigit() and len(codigo) == 9):
            flash('El código de alumno debe tener exactamente 9 dígitos numéricos.')
            return render_template('login.html')

        user = User.query.filter_by(codigo=codigo).first()
        if user and user.check_password(password):
            
            nuevo_token = secrets.token_hex(16)
            user.session_token = nuevo_token 
            db.session.commit()
            
            session['session_token'] = nuevo_token

            session.permanent = True
            login_user(user, remember=recordar)

            if user.is_admin:
                return redirect(url_for('revisor.panel'))
            else:
                return redirect(url_for('student.panel'))
        else:
            flash('Código o contraseña incorrectos. Intenta de nuevo.')
    
    return render_template('login.html')

@auth.route('/registro', methods=['GET', 'POST'])
def registro():
    if current_user.is_authenticated:
        if current_user.is_admin:
            return redirect(url_for('revisor.panel'))
        else:
            return redirect(url_for('student.panel'))

    if request.method == 'POST':
        codigo = request.form.get('codigo').strip()
        nombres = request.form.get('nombres').strip().title()
        apellidos = request.form.get('apellidos').strip().title()
        email = request.form.get('email').strip().lower()
        genero = request.form.get('genero')
        fecha_nac_str = request.form.get('fecha_nacimiento')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        clave_registro = request.form.get('clave_registro')

        if not (codigo.isdigit() and len(codigo) == 9):
            flash('El código de usuario debe tener exactamente 9 dígitos numéricos.')
            return render_template('registro.html')

        if password != confirm_password:
            flash('Las contraseñas no coinciden.')
            return render_template('registro.html')

        regex_password = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
        if not re.match(regex_password, password):
            flash('La contraseña debe tener al menos 8 caracteres, una mayúscula, una minúscula, un número y un carácter especial (@$!%*?&).')
            return render_template('registro.html')

        if not (email.endswith('@alumnos.udg.mx') or email.endswith('@academicos.udg.mx')):
            flash('El correo debe pertenecer a los dominios autorizados (@alumnos.udg.mx o @academicos.udg.mx).')
            return render_template('registro.html')

        if User.query.filter_by(codigo=codigo).first():
            flash('Este código ya está registrado.')
            return render_template('registro.html')
            
        if User.query.filter_by(email=email).first():
            flash('Este correo electrónico ya está registrado.')
            return render_template('registro.html')

        try:
            fecha_nacimiento = datetime.strptime(fecha_nac_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Formato de fecha de nacimiento incorrecto.')
            return render_template('registro.html')

        hashed_password = generate_password_hash(password)
        es_revisor = False
        CLAVE_SECRETA = os.environ.get('CLAVE_REVISOR_CUCEI')
        
        if clave_registro and CLAVE_SECRETA and clave_registro == CLAVE_SECRETA:
            es_revisor = True

        new_user = User(
            codigo=codigo,
            nombres=nombres,
            apellidos=apellidos,
            email=email,
            genero=genero,
            fecha_nacimiento=fecha_nacimiento,
            password_hash=hashed_password,
            is_admin=es_revisor
        )
        
        db.session.add(new_user)
        db.session.commit()

        if es_revisor:
            flash('¡Cuenta de Revisor creada con éxito! Ya puedes iniciar sesión.')
        else:
            flash('¡Cuenta creada con éxito! Ya puedes iniciar sesión.')
            
        return redirect(url_for('auth.login'))

    return render_template('registro.html')

@auth.route('/logout')
def logout():
    if current_user.is_authenticated:
        current_user.session_token = None
        db.session.commit()
    session.pop('session_token', None)
    
    logout_user()
    return redirect(url_for('auth.login'))