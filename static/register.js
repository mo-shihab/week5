document.getElementById('register-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const errorEl = document.getElementById('reg-error');
      errorEl.style.display = 'none';

      const skills = [...document.querySelectorAll('input[name="skills"]:checked')].map(c => c.value);

      const res = await fetch('/api/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: document.getElementById('username').value,
          email:    document.getElementById('email').value,
          password: document.getElementById('password').value,
          phone:    document.getElementById('phone').value,
          age:      document.getElementById('age').value,
          major:    document.getElementById('major').value,
          skills,
        })
      });

      const data = await res.json();
      if (res.ok) {
        localStorage.setItem('username', data.username);
        localStorage.setItem('token', data.token);
        window.location.href = '/profile';
      } else {
        errorEl.textContent = data.error;
        errorEl.style.display = 'block';
      }
    });