// Loaded on every page.
(function () {
  // Footer copyright year follows the calendar
  document.querySelectorAll('[data-year]').forEach(function (el) {
    var y = new Date().getFullYear();
    if (y >= 2026) el.textContent = y;
  });
  // "YouTube \u00b7 Jan 5" becomes "YouTube \u00b7 Coming soon" if that day has passed and the link isn't in yet
  document.querySelectorAll('.soon[data-release]').forEach(function (el) {
    var d = el.getAttribute('data-release').split('-');
    if (new Date() >= new Date(+d[0], d[1] - 1, +d[2] + 1)) el.querySelector('.when').textContent = 'Coming soon';
  });
})();
