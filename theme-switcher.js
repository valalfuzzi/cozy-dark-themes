/* Optional helper for themes.css. Load it in <head> (no defer) so the page
   never flashes the wrong theme:  <script src="theme-switcher.js"></script>

   CozyThemes.set("system")   follow the system (light by day, dark at night)
   CozyThemes.set("light")    always light
   CozyThemes.set("grafito")  always dark, soft gray
   CozyThemes.set("cafe")     always dark, espresso
   CozyThemes.set("ciruela")  always dark, plum
   CozyThemes.get()           the current choice

   In "system" mode the dark theme used at night is the last dark one picked.
   Choices are saved in localStorage, so they survive a reload. */
(function () {
  var KEY = "cozy-theme";
  var DARKS = ["grafito", "cafe", "ciruela"];
  var root = document.documentElement;

  function read() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }
  function save(state) {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* private mode */ }
  }
  function apply(state) {
    if (state.mode === "light" || state.mode === "dark") root.setAttribute("data-theme", state.mode);
    else root.removeAttribute("data-theme");
    root.setAttribute("data-dark", DARKS.indexOf(state.dark) >= 0 ? state.dark : "grafito");
  }

  function set(choice) {
    var state = read();
    if (choice === "system" || choice === "light") state.mode = choice;
    else if (DARKS.indexOf(choice) >= 0) { state.mode = "dark"; state.dark = choice; }
    else throw new Error("Unknown theme: " + choice);
    save(state);
    apply(state);
  }

  function get() {
    var state = read();
    return state.mode === "dark" ? (state.dark || "grafito") : (state.mode || "system");
  }

  apply(read());
  window.CozyThemes = { set: set, get: get };
})();
