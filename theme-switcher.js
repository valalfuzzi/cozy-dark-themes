/* Optional helper for themes.css. Load it in <head> (no defer) so the page
   never flashes the wrong theme:  <script src="theme-switcher.js"></script>

   CozyThemes.set("system")   follow the system (light by day, dark at night)
   CozyThemes.set("light")    always light
   CozyThemes.set("grafito")  always dark, soft gray
   CozyThemes.set("cafe")     always dark, espresso
   CozyThemes.set("ciruela")  always dark, plum
   CozyThemes.get()           the current choice

   With looks.css:
   CozyThemes.setLook("glass")    or "warm", "calm", "islands", "sheet", "windows"; "classic" goes back
   CozyThemes.getLook()           the current look

   In "system" mode the dark theme used at night is the last dark one picked.
   Choices are saved in localStorage, so they survive a reload. */
(function () {
  var KEY = "cozy-theme";
  var DARKS = ["grafito", "cafe", "ciruela"];
  var LOOKS = ["glass", "warm", "calm", "islands", "sheet", "windows"];
  var night = matchMedia("(prefers-color-scheme: dark)");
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
    var dark = DARKS.indexOf(state.dark) >= 0 ? state.dark : "grafito";
    root.setAttribute("data-dark", dark);
    var isDark = state.mode === "dark" || (state.mode !== "light" && night.matches);
    root.setAttribute("data-mode", isDark ? dark : "light");
    if (LOOKS.indexOf(state.look) >= 0) root.setAttribute("data-look", state.look);
    else root.removeAttribute("data-look");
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

  function setLook(look) {
    if (look !== "classic" && LOOKS.indexOf(look) < 0) throw new Error("Unknown look: " + look);
    var state = read();
    state.look = look;
    save(state);
    apply(state);
  }

  function getLook() {
    var look = read().look;
    return LOOKS.indexOf(look) >= 0 ? look : "classic";
  }

  apply(read());
  night.addEventListener("change", function () { apply(read()); });
  window.CozyThemes = { set: set, get: get, setLook: setLook, getLook: getLook };
})();
