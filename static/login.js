document.getElementById('login-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const errorEl = document.getElementById('login-error');
      errorEl.style.display = 'none';

      const res = await fetch('/api/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          username: document.getElementById('username').value,
          password: document.getElementById('password').value,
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