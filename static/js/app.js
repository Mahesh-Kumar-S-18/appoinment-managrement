/**
 * Hospital Appointment Management Portal - Frontend Logic
 */
const API_BASE = '';

function getToken() { return localStorage.getItem('token'); }
function getUser() { const u = localStorage.getItem('user'); return u ? JSON.parse(u) : null; }
function isLoggedIn() { return !!getToken(); }
function isAdmin() { const u = getUser(); return u && u.role === 'ADMIN'; }

function saveAuth(data) {
    localStorage.setItem('token', data.token);
    localStorage.setItem('user', JSON.stringify({ name: data.name, email: data.email, role: data.role }));
}

function logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    window.location.href = '/login.html';
}

async function api(endpoint, options = {}) {
    const token = getToken();
    const headers = { 'Content-Type': 'application/json', ...options.headers };
    if (token) headers['Authorization'] = 'Bearer ' + token;

    const res = await fetch(API_BASE + endpoint, { ...options, headers });
    const text = await res.text();
    let data;
    try { data = JSON.parse(text); } catch { data = text; }

    if (!res.ok) {
        const msg = data?.detail || data?.message || 'Something went wrong';
        throw new Error(typeof msg === 'object' ? JSON.stringify(msg) : msg);
    }
    return data;
}

function showAlert(containerId, message, type = 'error') {
    const container = document.getElementById(containerId);
    if (!container) return;
    const icons = { success: '✅', error: '❌', info: 'ℹ️' };
    container.innerHTML = `<div class="alert alert-${type}">${icons[type] || ''} ${message}</div>`;
    setTimeout(() => { if (container.firstChild) container.firstChild.style.opacity = '0'; }, 5000);
}

function renderNavbar(activePage) {
    const nav = document.getElementById('navbar');
    if (!nav) return;
    const user = getUser();
    const loggedIn = isLoggedIn();
    const admin = isAdmin();

    let links = '';
    if (!loggedIn) {
        links = `<a href="/login.html" class="${activePage === 'login' ? 'active' : ''}">Login</a>
                  <a href="/register.html" class="nav-btn-primary ${activePage === 'register' ? 'active' : ''}">Register</a>`;
    } else if (admin) {
        links = `<a href="/admin.html" class="${activePage === 'admin' ? 'active' : ''}">Admin Panel</a>
                  <span style="color:var(--text-muted);font-size:0.85rem">👋 ${user.name}</span>
                  <button class="nav-btn-outline" onclick="logout()">Logout</button>`;
    } else {
        links = `<a href="/dashboard.html" class="${activePage === 'dashboard' ? 'active' : ''}">My Appointments</a>
                  <a href="/book-appointment.html" class="${activePage === 'book' ? 'active' : ''}">Book</a>
                  <span style="color:var(--text-muted);font-size:0.85rem">👋 ${user.name}</span>
                  <button class="nav-btn-outline" onclick="logout()">Logout</button>`;
    }

    nav.innerHTML = `<nav class="navbar">
        <a href="/" class="navbar-brand"><div class="logo-icon">🏥</div> MedConnect</a>
        <div class="navbar-links">${links}</div>
    </nav>`;
}

function requireAuth() {
    if (!isLoggedIn()) { window.location.href = '/login.html'; return false; }
    return true;
}
function requireAdmin() {
    if (!requireAuth()) return false;
    if (!isAdmin()) { window.location.href = '/dashboard.html'; return false; }
    return true;
}
