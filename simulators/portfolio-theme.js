(() => {
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  function updateTheme() {
    let saved;
    try {
      saved = localStorage.getItem("theme");
    } catch (error) {
      console.warn("Unable to read the portfolio theme preference:", error);
    }
    document.documentElement.dataset.bsTheme = saved === "light" || saved === "dark"
      ? saved : (system.matches ? "dark" : "light");
  }
  updateTheme();
  system.addEventListener("change", updateTheme);
  window.addEventListener("storage", (event) => {
    if (event.key === "theme" || event.key === null) updateTheme();
  });
})();
