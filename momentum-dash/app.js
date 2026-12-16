// Momentum Dash replica: clock, greeting, daily focus, intentions, tasks,
// quick links, a focus timer, notes and a quote.
// Everything is saved in the browser's localStorage, so it stays on this computer.

const $ = (id) => document.getElementById(id);

// ---------- Storage helpers ----------

function load(key, fallback) {
  const value = localStorage.getItem(key);
  return value === null ? fallback : JSON.parse(value);
}

function save(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}

function todayKey() {
  return new Date().toDateString(); // e.g. "Tue Dec 15 2026"
}

// Focus and intentions belong to one day. On a new day they start empty.
function loadDay() {
  const day = load("day", null);
  if (!day || day.date !== todayKey()) {
    return { date: todayKey(), focus: "", focusDone: false, intentions: [] };
  }
  return day;
}

let day = loadDay();
let tasks = load("tasks", []); // tasks are kept until you delete them

// ---------- Clock, date and greeting ----------

function updateClock() {
  const now = new Date();
  $("clock").textContent = now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
  $("date").textContent = now.toLocaleDateString([], { weekday: "long", day: "numeric", month: "long" });

  const hour = now.getHours();
  $("greeting-text").textContent =
    hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening";

  // Reset focus and intentions if the tab stays open past midnight
  if (day.date !== todayKey()) {
    day = loadDay();
    renderDay();
  }
}

// ---------- Name ----------

function renderName() {
  const name = load("name", "");
  $("name").textContent = name;
  $("name-wrap").classList.toggle("hidden", !name);
  $("name-form").classList.toggle("hidden", Boolean(name));
  // Ask for the name first, then for the focus
  if (!name) $("focus-form").classList.add("hidden");
}

$("name-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const name = $("name-input").value.trim();
  if (!name) return;
  save("name", name);
  renderName();
  renderDay();
});

$("name").addEventListener("click", () => {
  const name = prompt("Change your name:", load("name", ""));
  if (name && name.trim()) {
    save("name", name.trim());
    renderName();
  }
});

// ---------- Focus and intentions (reset every day) ----------

function renderDay() {
  const hasName = Boolean(load("name", ""));
  $("focus-form").classList.toggle("hidden", !hasName || Boolean(day.focus));
  $("focus-view").classList.toggle("hidden", !day.focus);
  $("focus-text").textContent = day.focus;
  $("focus-done").checked = day.focusDone;

  const list = $("intention-list");
  list.replaceChildren();
  day.intentions.forEach((text, index) => {
    const li = document.createElement("li");
    li.append(text); // plain text, never HTML
    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = "×";
    remove.title = "Remove";
    remove.addEventListener("click", () => {
      day.intentions.splice(index, 1);
      saveDay();
    });
    li.append(remove);
    list.append(li);
  });
}

function saveDay() {
  save("day", day);
  renderDay();
}

$("focus-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const text = $("focus-input").value.trim();
  if (!text) return;
  day.focus = text;
  day.focusDone = false;
  $("focus-input").value = "";
  saveDay();
});

$("focus-done").addEventListener("change", (event) => {
  day.focusDone = event.target.checked;
  saveDay();
});

$("focus-clear").addEventListener("click", () => {
  day.focus = "";
  day.focusDone = false;
  saveDay();
});

$("intention-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const text = $("intention-input").value.trim();
  if (!text) return;
  day.intentions.push(text);
  $("intention-input").value = "";
  saveDay();
});

// ---------- Task tracker ----------

function renderTasks() {
  const list = $("task-list");
  list.replaceChildren();
  tasks.forEach((task, index) => {
    const li = document.createElement("li");

    const label = document.createElement("label");
    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.checked = task.done;
    checkbox.addEventListener("change", () => {
      task.done = checkbox.checked;
      saveTasks();
    });
    const text = document.createElement("span");
    text.textContent = task.text;
    label.append(checkbox, text);

    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = "×";
    remove.title = "Delete task";
    remove.addEventListener("click", () => {
      tasks.splice(index, 1);
      saveTasks();
    });

    li.append(label, remove);
    list.append(li);
  });

  const open = tasks.filter((task) => !task.done).length;
  $("tasks-count").textContent = tasks.length ? `(${open})` : "";
  $("tasks-empty").classList.toggle("hidden", tasks.length > 0);
  $("tasks-clear-done").classList.toggle("hidden", !tasks.some((task) => task.done));
}

function saveTasks() {
  save("tasks", tasks);
  renderTasks();
}

$("task-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const text = $("task-input").value.trim();
  if (!text) return;
  tasks.push({ text, done: false });
  $("task-input").value = "";
  saveTasks();
});

$("tasks-clear-done").addEventListener("click", () => {
  tasks = tasks.filter((task) => !task.done);
  saveTasks();
});

// ---------- Side panels (only one of Notes / Tasks is open at a time) ----------

function showSidePanel(name) {
  // name is "tasks", "notes" or null (= close both)
  $("tasks-panel").classList.toggle("hidden", name !== "tasks");
  $("notes-panel").classList.toggle("hidden", name !== "notes");
  save("openPanel", name);
}

$("tasks-toggle").addEventListener("click", () => {
  const isOpen = !$("tasks-panel").classList.contains("hidden");
  showSidePanel(isOpen ? null : "tasks");
  if (!isOpen) $("task-input").focus();
});

$("notes-toggle").addEventListener("click", () => {
  const isOpen = !$("notes-panel").classList.contains("hidden");
  showSidePanel(isOpen ? null : "notes");
  if (!isOpen) $("notes-text").focus();
});

// ---------- Notes scratchpad ----------

function renderNotes() {
  // Do not overwrite the text while the user is typing in this tab
  if (document.activeElement !== $("notes-text")) {
    $("notes-text").value = load("notes", "");
  }
}

$("notes-text").addEventListener("input", (event) => {
  save("notes", event.target.value); // saved on every key press
});

// ---------- Quick links ----------

let links = load("links", []);

// Turn "github.com" into "https://github.com/". Only http and https are allowed,
// so that no "javascript:" or other unsafe links can be saved.
function normalizeUrl(text) {
  let url = text.trim();
  if (!/^https?:\/\//i.test(url)) url = "https://" + url;
  try {
    const parsed = new URL(url);
    const isWeb = parsed.protocol === "http:" || parsed.protocol === "https:";
    return isWeb && parsed.hostname.includes(".") ? parsed.href : null;
  } catch {
    return null;
  }
}

function renderLinks() {
  const list = $("link-list");
  list.replaceChildren();
  links.forEach((link, index) => {
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = link.url;
    a.textContent = link.name;
    a.title = link.url;
    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = "×";
    remove.title = "Remove link";
    remove.addEventListener("click", () => {
      links.splice(index, 1);
      saveLinks();
    });
    li.append(a, remove);
    list.append(li);
  });
  $("links-empty").classList.toggle("hidden", links.length > 0);
}

function saveLinks() {
  save("links", links);
  renderLinks();
}

$("links-toggle").addEventListener("click", () => {
  $("links-panel").classList.toggle("hidden");
});

$("link-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const url = normalizeUrl($("link-url").value);
  $("link-error").classList.toggle("hidden", Boolean(url));
  if (!url) return;
  const name = $("link-name").value.trim() || new URL(url).hostname.replace(/^www\./, "");
  links.push({ name, url });
  $("link-name").value = "";
  $("link-url").value = "";
  saveLinks();
});

// ---------- Focus timer (Pomodoro) ----------

const DURATIONS = { focus: 25 * 60 * 1000, break: 5 * 60 * 1000 };

// The end time is saved, so the timer keeps running when you open a new tab
let timer = load("timer", { mode: "focus", running: false, remaining: DURATIONS.focus, endsAt: null });

function timeLeft() {
  return timer.running ? Math.max(0, timer.endsAt - Date.now()) : timer.remaining;
}

function formatTime(ms) {
  const totalSeconds = Math.ceil(ms / 1000);
  const minutes = String(Math.floor(totalSeconds / 60)).padStart(2, "0");
  const seconds = String(totalSeconds % 60).padStart(2, "0");
  return `${minutes}:${seconds}`;
}

function beep() {
  // A short, soft tone made in the browser (no sound file needed)
  try {
    const audio = new AudioContext();
    const tone = audio.createOscillator();
    tone.frequency.value = 660;
    tone.connect(audio.destination);
    tone.start();
    tone.stop(audio.currentTime + 0.4);
  } catch {
    // sound is optional
  }
}

let timerMessage = ""; // shown for a moment after a session ends

function setTimer(changes) {
  timer = { ...timer, ...changes };
  save("timer", timer);
  renderTimer();
}

function renderTimer() {
  const left = timeLeft();

  // Time is up: switch to the other mode and wait for the user to start it
  if (timer.running && left === 0) {
    const next = timer.mode === "focus" ? "break" : "focus";
    beep();
    timerMessage = next === "break" ? "Well done! Take a break" : "Break over";
    setTimer({ mode: next, running: false, remaining: DURATIONS[next], endsAt: null });
    return;
  }

  const modeName = timer.mode === "focus" ? "Focus" : "Break";
  $("timer-mode").textContent = timerMessage || modeName;
  $("timer-time").textContent = formatTime(left);
  $("timer-start").textContent = timer.running ? "Pause" : "Start";
  $("timer-switch").textContent = timer.mode === "focus" ? "Break" : "Focus";
  document.title = timer.running ? `${formatTime(left)} · ${modeName}` : "New Tab";
}

$("timer-start").addEventListener("click", () => {
  timerMessage = "";
  if (timer.running) {
    setTimer({ running: false, remaining: timeLeft(), endsAt: null });
  } else {
    setTimer({ running: true, endsAt: Date.now() + timer.remaining });
  }
});

$("timer-reset").addEventListener("click", () => {
  timerMessage = "";
  setTimer({ running: false, remaining: DURATIONS[timer.mode], endsAt: null });
});

$("timer-switch").addEventListener("click", () => {
  timerMessage = "";
  const next = timer.mode === "focus" ? "break" : "focus";
  setTimer({ mode: next, running: false, remaining: DURATIONS[next], endsAt: null });
});

// ---------- Keep several open tabs in sync ----------

// The "storage" event fires in the other tabs when one tab changes localStorage
window.addEventListener("storage", () => {
  day = loadDay();
  tasks = load("tasks", []);
  links = load("links", []);
  timer = load("timer", timer);
  renderName();
  renderDay();
  renderTasks();
  renderLinks();
  renderNotes();
  renderTimer();
});

// ---------- Quote of the day ----------

const QUOTES = [
  ["Well begun is half done.", "Aristotle"],
  ["The journey of a thousand miles begins with one step.", "Lao Tzu"],
  ["It does not matter how slowly you go as long as you do not stop.", "Confucius"],
  ["We suffer more often in imagination than in reality.", "Seneca"],
  ["Well done is better than well said.", "Benjamin Franklin"],
];

function showQuote() {
  // Same quote for the whole day, a different one the next day
  const dayNumber = Math.floor(Date.now() / 86400000);
  const [text, author] = QUOTES[dayNumber % QUOTES.length];
  $("quote").textContent = `“${text}” — ${author}`;
}

// ---------- Start ----------

renderName();
renderDay();
renderTasks();
showQuote();
renderLinks();
renderNotes();
renderTimer();
updateClock();
setInterval(() => {
  updateClock();
  renderTimer();
}, 1000);
showSidePanel(load("openPanel", null));
