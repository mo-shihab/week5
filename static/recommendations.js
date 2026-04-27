async function loadRecs() {
    const username = localStorage.getItem('username');
    const token = localStorage.getItem('token');
    const grid = document.getElementById('rec-grid');
    try {
        const url = username
            ? `/api/recommendations?username=${username}`
            : '/api/recommendations';
        const res = await fetch(url, {
            headers: {
                'Authorization': 'Bearer ' + token
            }
        });
        if (!res.ok) throw new Error('Failed to load');
        const recs = await res.json();
        if (!recs.length) {
            grid.innerHTML = '<p style="color:var(--muted);font-size:14px;">No recommendations found.</p>';
            return;
        }
        grid.innerHTML = recs.map(c => `
            <a href="/course-details?id=${c.id}" class="rec-card">
                <span class="rec-tag">${c.skill_requirements || 'General'}</span>
                <h3>${c.title}</h3>
                <p>${c.description || ''}</p>
                <span class="rec-link">View Course →</span>
            </a>
        `).join('');
    } catch (err) {
        grid.innerHTML = '<p style="color:var(--muted);font-size:14px;">Failed to load recommendations.</p>';
        console.error(err);
    }
}

loadRecs();