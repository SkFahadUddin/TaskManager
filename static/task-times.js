document.addEventListener('DOMContentLoaded', function() {
  const cells = document.querySelectorAll('.task-time[data-utc]');

  cells.forEach(cell => {
    const utcString = cell.getAttribute('data-utc');
    if (!utcString) return;

    const date = new Date(utcString); // now reads UTC correctly

    if (isNaN(date.getTime())) {
      cell.textContent = 'Invalid date';
      return;
    }

    const options = {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    };

    cell.textContent = date.toLocaleString(undefined, options);
  });
});
