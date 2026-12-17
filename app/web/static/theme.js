// Runs before first paint, so a dark-mode visitor never sees a white flash.
try {
  const saved = localStorage.getItem("ag_theme");
  if (saved) document.documentElement.dataset.theme = saved;
} catch (e) { /* private mode */ }
