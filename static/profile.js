async function loadProfile() {
    const username = localStorage.getItem('username');
    if (!username) {
        window.location.href = '/login';
        return;
    }
    try {
        const token = localStorage.getItem('token');
        const res = await fetch(`/api/profile?username=${username}`, {
            headers: {
                'Authorization': 'Bearer ' + token
            }
        });
        if (!res.ok) { window.location.href = '/login'; return; }
        const user = await res.json();
        document.getElementById('avatar-initials').textContent =
            user.username.slice(0, 2).toUpperCase();
        document.getElementById('profile-username').textContent = user.username;
        document.getElementById('profile-major').textContent   = user.major || 'No major set';
        document.getElementById('profile-email').textContent   = user.email;
        document.getElementById('profile-phone').textContent   = user.phone || '—';
        document.getElementById('profile-age').textContent     = user.age   || '—';
        const skillsEl = document.getElementById('skills-list');
        skillsEl.innerHTML = user.skills.length
            ? user.skills.map(s => `<li>${s}</li>`).join('')
            : '<li style="color:var(--muted);">No skills listed yet.</li>';
    } catch (_) {
        window.location.href = '/login';
    }
}

document.getElementById('logout-btn').addEventListener('click', (e) => {
    e.preventDefault();
    localStorage.removeItem('username');
    localStorage.removeItem('token');
    window.location.href = '/login';
});

loadProfile();