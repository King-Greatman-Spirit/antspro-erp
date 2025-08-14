// Dark/Light Mode Toggle Script: 
// Detects system preference or saved theme, applies it on page load, 
// and updates theme + icon dynamically when the toggle button is clicked.
document.addEventListener('DOMContentLoaded', function () {
    const toggleBtn = document.getElementById('darkModeToggle');
    const icon = document.getElementById('darkModeIcon');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;

    // Load saved theme or system default
    const currentTheme = localStorage.getItem('theme') || (prefersDark ? 'dark' : 'light');
    setTheme(currentTheme);

    toggleBtn.addEventListener('click', function () {
        const newTheme = document.body.classList.contains('dark-mode') ? 'light' : 'dark';
        setTheme(newTheme);
    });

    function setTheme(theme) {
        if (theme === 'dark') {
            document.body.classList.add('dark-mode');
            icon.classList.remove('fa-sun');
            icon.classList.add('fa-moon');
        } else {
            document.body.classList.remove('dark-mode');
            icon.classList.remove('fa-moon');
            icon.classList.add('fa-sun');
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

// Handles "Scroll to Top" button visibility and smooth scrolling behavior
const scrollTopBtn = document.getElementById("scrollTopBtn");

// Show/hide button on scroll
window.addEventListener("scroll", () => {
    if (window.scrollY > 100) {
        scrollTopBtn.classList.add("show");
    } else {
        scrollTopBtn.classList.remove("show");
    }
});

// Smooth scroll to top
scrollTopBtn.addEventListener("click", () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
});