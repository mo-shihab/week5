let courses = [];

async function init() {
    const token = localStorage.getItem('token');
    const res = await fetch('/api/courses', {
        headers: {
            'Authorization': 'Bearer ' + token
        }
    });
    courses = await res.json();
    renderCourses(courses);
}

function levelClass(level) {
    return { Beginner: 'level-beginner', Intermediate: 'level-intermediate', Advanced: 'level-advanced' }[level] || '';
}

function renderCourses(list) {
    const grid = document.getElementById('courses-grid');
    if (!list.length) {
        grid.innerHTML = '<p style="color:var(--muted);font-size:14px;">No courses found.</p>';
        return;
    }
    grid.innerHTML = list.map(c => `
        <a href="/course-details?id=${c.id}" class="course-card">
            <div class="course-card-top">
                <span class="course-level ${levelClass(c.level)}">${c.level || ''}</span>
                <span class="course-duration">${c.duration || ''}</span>
            </div>
            <h3>${c.title}</h3>
            <p>${c.description || ''}</p>
            <div class="course-card-footer">
                <span class="course-instructor">👤 ${c.instructor}</span>
                <span class="course-arrow">→</span>
            </div>
        </a>
    `).join('');
}

function filterCourses() {
    const query = document.getElementById('search-input').value.toLowerCase();
    const level = document.getElementById('filter-level').value;
    renderCourses(courses.filter(c =>
        (c.title.toLowerCase().includes(query) || (c.description || '').toLowerCase().includes(query)) &&
        (!level || c.level === level)
    ));
}

init();

document.getElementById('search-input').addEventListener('input', filterCourses);
document.getElementById('filter-level').addEventListener('change', filterCourses);
document.getElementById('filter-topic').addEventListener('change', filterCourses);