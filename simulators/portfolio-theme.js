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

  function setTheme(mode) {
    try {
      if (mode === "system") {
        localStorage.removeItem("theme");
      } else {
        localStorage.setItem("theme", mode);
      }
    } catch (error) {
      console.warn("Unable to save the portfolio theme preference:", error);
    }

    document.documentElement.dataset.bsTheme = mode === "system"
      ? (system.matches ? "dark" : "light") : mode;
  }

  updateTheme();

  function initializeControls() {
    document.querySelectorAll("[data-theme-mode]").forEach((button) => {
      button.addEventListener("click", () => {
        setTheme(button.dataset.themeMode);
        button.closest("details")?.removeAttribute("open");
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initializeControls, { once: true });
  } else {
    initializeControls();
  }

  system.addEventListener("change", updateTheme);
  window.addEventListener("storage", (event) => {
    if (event.key === "theme" || event.key === null) updateTheme();
  });
})();
