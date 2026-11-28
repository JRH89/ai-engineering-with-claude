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

  // Scroll the active lesson into view inside the course sidebar.
  const activeSidebarItem = document.querySelector(".sidebar-nav a.is-active");
  if (activeSidebarItem && typeof activeSidebarItem.scrollIntoView === "function") {
    activeSidebarItem.scrollIntoView({ block: "nearest" });
  }

  // Keyboard shortcuts: Alt+Left / Alt+Right move between previous and next lessons.
  document.addEventListener("keydown", (event) => {
    if (!event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
      return;
    }
    const target = event.target;
    if (target && /^(INPUT|TEXTAREA|SELECT)$/.test(target.tagName)) {
      return;
    }
    if (event.key === "ArrowLeft") {
      const prev = document.querySelector("[data-prev-lesson]");
      if (prev && prev.href) {
        event.preventDefault();
        window.location.href = prev.href;
      }
    } else if (event.key === "ArrowRight") {
      const next = document.querySelector("[data-next-lesson]");
      if (next && next.href) {
        event.preventDefault();
        window.location.href = next.href;
      }
    }
  });
})();
