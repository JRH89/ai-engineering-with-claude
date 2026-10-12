"use strict";

(() => {
  const storageKey = "ai-engineering-workspace-theme";
  const root = document.documentElement;
  const toggle = document.querySelector("[data-theme-toggle]");
  const systemTheme = window.matchMedia("(prefers-color-scheme: dark)");
  let savedTheme = null;

  try {
    const stored = window.localStorage.getItem(storageKey);
    if (stored === "dark" || stored === "light") {
      savedTheme = stored;
    }
  } catch {
    // Keep the toggle usable when browser storage is disabled.
  }

  function applyTheme(theme) {
    root.dataset.theme = theme;
    if (toggle) {
      const nextTheme = theme === "dark" ? "light" : "dark";
      toggle.textContent = nextTheme === "dark" ? "Dark mode" : "Light mode";
      toggle.setAttribute("aria-label", `Switch to ${nextTheme} mode`);
      toggle.setAttribute("aria-pressed", String(theme === "dark"));
    }
  }

  applyTheme(savedTheme || (systemTheme.matches ? "dark" : "light"));

  if (toggle) {
    toggle.addEventListener("click", () => {
      const nextTheme = root.dataset.theme === "dark" ? "light" : "dark";
      savedTheme = nextTheme;
      try {
        window.localStorage.setItem(storageKey, nextTheme);
      } catch {
        // Apply the choice for this page even if it cannot be persisted.
      }
      applyTheme(nextTheme);
    });
  }

  systemTheme.addEventListener("change", (event) => {
    if (!savedTheme) {
      applyTheme(event.matches ? "dark" : "light");
    }
  });
})();
