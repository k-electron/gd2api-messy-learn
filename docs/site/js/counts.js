// Fills in how much went into the shop and what it came to, wherever a page says data-count, from data/counts.json (tools/build_site_data.py).
export const counts = async (folder) => {
  const found = await fetch(`${folder}counts.json`).then((r) => (r.ok ? r.json() : {})).catch(() => ({}));
  document.querySelectorAll('[data-count]').forEach((e) => { const n = found[e.dataset.count]; if (n) e.textContent = typeof n === 'number' ? n.toLocaleString('en-US') : n; });
};
