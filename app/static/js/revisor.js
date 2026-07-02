setTimeout(() => {
    const alertas = document.querySelectorAll('.flash-alert');
    alertas.forEach(alerta => {
        alerta.style.transition = 'opacity 0.5s ease-out, transform 0.5s ease-out';
        alerta.style.opacity = '0';
        alerta.style.transform = 'translateY(-10px)';
        setTimeout(() => alerta.remove(), 500);
    });
}, 4000);

function toggleMenu() {
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('mobile-overlay');
    sidebar.classList.toggle('-translate-x-full');
    overlay.classList.toggle('hidden');
}

function toggleDropdown() {
    const dropdown = document.getElementById('user-dropdown');
    dropdown.classList.toggle('hidden');
}

window.addEventListener('click', function(e) {
    const dropdown = document.getElementById('user-dropdown');
    const button = dropdown.previousElementSibling;
    if (dropdown && button && !button.contains(e.target) && !dropdown.contains(e.target)) {
        dropdown.classList.add('hidden');
    }
});

function cambiarVista(vistaId, boton) {
    document.getElementById('vista-dashboard').classList.add('hidden');
    document.getElementById('vista-alumnos').classList.add('hidden');
    
    document.getElementById('vista-' + vistaId).classList.remove('hidden');

    const botones = document.querySelectorAll('.nav-btn');
    botones.forEach(btn => {
        btn.classList.remove('bg-orange-50', 'dark:bg-orange-900/20', 'text-orange-600', 'dark:text-orange-500');
        btn.classList.add('text-gray-600', 'dark:text-zinc-400', 'hover:bg-gray-100', 'dark:hover:bg-[#2a2a2d]');
    });

    boton.classList.remove('text-gray-600', 'dark:text-zinc-400', 'hover:bg-gray-100', 'dark:hover:bg-[#2a2a2d]');
    boton.classList.add('bg-orange-50', 'dark:bg-orange-900/20', 'text-orange-600', 'dark:text-orange-500');

    if (window.innerWidth < 768) {
        toggleMenu();
    }
}

function toggleAcordeon(rowId, iconId) {
    const row = document.getElementById(rowId);
    const icon = document.getElementById(iconId);
    
    if (row.classList.contains('hidden')) {
        row.classList.remove('hidden');
        icon.classList.add('rotate-180');
    } else {
        row.classList.add('hidden');
        icon.classList.remove('rotate-180');
    }
}

function abrirPrevisualizacion(pdfUrl, titulo) {
    document.getElementById('modal-title').textContent = titulo;
    document.getElementById('pdf-viewer').src = pdfUrl;
    document.getElementById('pdf-modal').classList.remove('hidden');
}

function cerrarPrevisualizacion() {
    document.getElementById('pdf-modal').classList.add('hidden');
    document.getElementById('pdf-viewer').src = ""; 
}

function abrirModalEvaluacion(boton) {
    const actionUrl = boton.getAttribute('data-url');
    const titulo = boton.getAttribute('data-titulo');
    const desc = boton.getAttribute('data-desc');
    const alumnoNombre = boton.getAttribute('data-alumno');
    const horas = boton.getAttribute('data-horas');

    document.getElementById('form-evaluacion').action = actionUrl;
    document.getElementById('eval-alumno').textContent = "Alumno: " + alumnoNombre;
    document.getElementById('eval-titulo').textContent = "Actividad: " + titulo;
    document.getElementById('eval-horas').textContent = "Horas solicitadas: " + horas + " hrs";
    document.getElementById('eval-desc').textContent = desc;
    
    document.getElementById('evaluacion-modal').classList.remove('hidden');
}

function cerrarModalEvaluacion() {
    document.getElementById('evaluacion-modal').classList.add('hidden');
    document.getElementById('form-evaluacion').reset();
}

function abrirModalPassword() {
    const dropdown = document.getElementById('user-dropdown');
    if(dropdown) dropdown.classList.add('hidden');
    document.getElementById('password-modal').classList.remove('hidden');
}

function cerrarModalPassword() {
    document.getElementById('password-modal').classList.add('hidden');
}

function confirmarLogout() {
    const dropdown = document.getElementById('user-dropdown');
    if(dropdown) dropdown.classList.add('hidden');
    document.getElementById('logout-modal').classList.remove('hidden');
}

function cerrarModalLogout() {
    document.getElementById('logout-modal').classList.add('hidden');
}

let tiempoInactivo;
function resetearTemporizador() {
    clearTimeout(tiempoInactivo);
    tiempoInactivo = setTimeout(() => {
        window.location.href = LOGOUT_URL; 
    }, 300000);
}

function filtrarAlumnos() {
    const input = document.getElementById('buscador-alumnos');
    const filtro = input.value.toLowerCase();
    const filas = document.querySelectorAll('.fila-alumno-busqueda');
    let resultadosVisibles = 0;

    filas.forEach(fila => {
        const nombre = fila.getAttribute('data-nombre');
        const codigo = fila.getAttribute('data-codigo');
        const clickAttr = fila.getAttribute('onclick');
        const idMatch = clickAttr.match(/'([^']+)'/);
        const historialId = idMatch ? idMatch[1] : null;
        const historialRow = document.getElementById(historialId);

        if (nombre.includes(filtro) || codigo.includes(filtro)) {
            fila.style.display = '';
            resultadosVisibles++;
        } else {
            fila.style.display = 'none';
            if (historialRow && !historialRow.classList.contains('hidden')) {
                historialRow.classList.add('hidden');
            }
        }
    });

    const mensajeVacio = document.getElementById('mensaje-sin-resultados');
    if (resultadosVisibles === 0) {
        mensajeVacio.classList.remove('hidden');
    } else {
        mensajeVacio.classList.add('hidden');
    }
}

window.onload = resetearTemporizador;
document.onmousemove = resetearTemporizador;
document.onkeypress = resetearTemporizador;
document.onscroll = resetearTemporizador;
document.onclick = resetearTemporizador;
document.ontouchstart = resetearTemporizador;