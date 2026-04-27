const params = new URLSearchParams(location.search);
const id = params.get('id');

if (!id) {
    document.getElementById('course-title').textContent = 'No course selected.';
} else {
    loadCourse();
}

async function loadCourse() {
    try {
        const token = localStorage.getItem('token');
        const res = await fetch(`/api/courses/${id}`, {
            headers: {
                'Authorization': 'Bearer ' + token
            }
        });
        if (!res.ok) {
            document.getElementById('course-title').textContent = 'Course not found.';
            return;
        }
        const course = await res.json();

        document.title = course.title + ' — LearnPath';
        document.getElementById('course-title').textContent    = course.title;
        document.getElementById('course-desc').textContent     = course.description || '';
        document.getElementById('meta-instructor').textContent = course.instructor  || '—';
        document.getElementById('meta-skills').textContent     = course.skill_requirements || 'None';
        document.getElementById('about-text').textContent      = course.description || 'No description available.';

        const skillsRaw = course.skill_requirements || 'None';
        document.getElementById('skill-tags').innerHTML = skillsRaw
            .split(',')
            .map(s => `<span class="skill-tag">${s.trim()}</span>`)
            .join('');
    } catch (err) {
        document.getElementById('course-title').textContent = 'Failed to load course.';
        console.error(err);
    }
}

document.getElementById('enroll-btn').addEventListener('click', async () => {
    const username = localStorage.getItem('username') || 'guest';
    const token = localStorage.getItem('token');
    try {
        const res = await fetch('/api/enroll', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': 'Bearer ' + token
            },
            body: JSON.stringify({ course: id, username })
        });
        const data = await res.json();
        alert(data.message || 'Enrolled!');
    } catch (err) {
        alert('Enrollment failed. Please try again.');
    }
});