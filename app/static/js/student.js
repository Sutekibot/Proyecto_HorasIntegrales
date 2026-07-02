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
    document.getElementById('vista-subir').classList.add('hidden');
    
    document.getElementById('vista-' + vistaId).classList.remove('hidden');

    const botones = document.querySelectorAll('.nav-btn');
    botones.forEach(btn => {
        btn.classList.remove('bg-blue-50', 'dark:bg-blue-900/20', 'text-blue-700', 'dark:text-blue-400');
        btn.classList.add('text-gray-600', 'dark:text-zinc-400', 'hover:bg-gray-100', 'dark:hover:bg-[#2a2a2d]');
    });

    boton.classList.remove('text-gray-600', 'dark:text-zinc-400', 'hover:bg-gray-100', 'dark:hover:bg-[#2a2a2d]');
    boton.classList.add('bg-blue-50', 'dark:bg-blue-900/20', 'text-blue-700', 'dark:text-blue-400');

    if (window.innerWidth < 768) {
        toggleMenu();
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

function abrirModalPassword() {
    const dropdown = document.getElementById('user-dropdown');
    if(dropdown) dropdown.classList.add('hidden');
    document.getElementById('password-modal').classList.remove('hidden');
}

function cerrarModalPassword() {
    document.getElementById('password-modal').classList.add('hidden');
}

let formularioAEliminar = null;

function confirmarEliminacion(formId) {
    formularioAEliminar = formId;
    document.getElementById('delete-modal').classList.remove('hidden');
}

function cerrarModalEliminar() {
    formularioAEliminar = null;
    document.getElementById('delete-modal').classList.add('hidden');
}

function ejecutarEliminacion() {
    if (formularioAEliminar) {
        document.getElementById(formularioAEliminar).submit();
    }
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

window.onload = resetearTemporizador;
document.onmousemove = resetearTemporizador;
document.onkeypress = resetearTemporizador;
document.onscroll = resetearTemporizador;
document.onclick = resetearTemporizador;
document.ontouchstart = resetearTemporizador;