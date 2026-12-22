(() => {
  const input = document.querySelector('#resource-search');
  if (!input) return;
  const area = document.querySelector('#search-area');
  const grid = document.querySelector('#category-grid');
  const panel = document.querySelector('#search-results');
  const status = document.querySelector('#search-status');
  const rows = [...panel.querySelectorAll('.result')];
  area.hidden = false;
  const update = () => {
    const query = input.value.trim().toLowerCase();
    const tokens = query.split(/\s+/).filter(Boolean);
    panel.hidden = tokens.length === 0;
    grid.hidden = tokens.length > 0;
    let count = 0;
    rows.forEach(row => {
      const matches = tokens.every(token => row.textContent.toLowerCase().includes(token));
      row.hidden = !matches;
      if (matches) count++;
    });
    status.textContent = count ? `${count} matching resource${count === 1 ? '' : 's'}` : 'No matching resources. Try a different term.';
  };
  input.addEventListener('input', update);
  update();
})();
