document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.nav-link').forEach(function (link) {
    if (link.href === window.location.href) {
      link.classList.add('active');
      link.style.background = 'rgba(255,255,255,0.08)';
    }
  });
});
