document.addEventListener('DOMContentLoaded', function () {
    const toggleBtn = document.getElementById('darkModeToggle');
    const icon = document.getElementById('darkModeIcon');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

    // Check saved theme or system preference
    const currentTheme = localStorage.getItem('theme') || (prefersDark ? 'dark' : 'light');
    setTheme(currentTheme);

    toggleBtn.addEventListener('click', function () {
        const newTheme = document.body.classList.contains('dark-mode') ? 'light' : 'dark';
        setTheme(newTheme);
    });

    function setTheme(theme) {
        if (theme === 'dark') {
            document.body.classList.add('dark-mode');
            icon.classList.remove('bi-moon-fill');
            icon.classList.add('bi-sun-fill');
        } else {
            document.body.classList.remove('dark-mode');
            icon.classList.remove('bi-sun-fill');
            icon.classList.add('bi-moon-fill');
        }
        localStorage.setItem('theme', theme);
    }
});


// 10 minutes = 600 seconds
let countdownTime = 600;
const countdownElement = document.getElementById('countdown');

function updateCountdown() {
  const minutes = Math.floor(countdownTime / 60);
  const seconds = countdownTime % 60;
  countdownElement.textContent = `${minutes}:${seconds.toString().padStart(2, '0')}`;

  if (countdownTime <= 0) {
    clearInterval(timer);
    countdownElement.textContent = "Expired";
    countdownElement.classList.remove("text-danger");
    countdownElement.classList.add("text-muted");
  }

  countdownTime--;
}

const timer = setInterval(updateCountdown, 1000);
updateCountdown();
