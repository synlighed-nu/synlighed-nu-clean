const STORAGE_KEY = "synlighed-energi-gaet";
const QUESTIONS = ["hurtigere", "billigere", "regler"];
const POLL_CLOSED_TEXT = "Vælg et svar, og se med det samme, om du gættede rigtigt.";

function readAnswers() {
  try {
    const parsed = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    return parsed && typeof parsed === "object" ? parsed : {};
  } catch {
    return {};
  }
}

function saveAnswer(question, choice) {
  const answers = readAnswers();
  answers[question] = choice;
  localStorage.setItem(STORAGE_KEY, JSON.stringify(answers));
}

function renderQuizResult(card, choice) {
  const correct = card.dataset.correct;
  const result = card.querySelector(".guess-result");
  const verdict = card.querySelector(".guess-verdict");
  const bars = card.querySelector(".guess-bars");
  const total = card.querySelector(".guess-total");
  const note = card.querySelector(".guess-note");
  if (!result || !verdict) return;

  verdict.textContent = choice === correct ? "Rigtigt gættet." : "Ikke helt. Det rigtige svar er " + correct + ".";
  verdict.className = "guess-verdict " + (choice === correct ? "is-right" : "is-wrong");

  if (bars) bars.hidden = true;
  if (total) total.hidden = true;
  if (note) note.hidden = true;

  result.hidden = false;
  card.querySelectorAll(".guess-choice").forEach((button) => {
    button.disabled = true;
    button.setAttribute("aria-pressed", button.dataset.choice === choice ? "true" : "false");
  });
}

function setupPoll() {
  const status = document.querySelector("#gaet-status");
  if (status) status.textContent = POLL_CLOSED_TEXT;

  const answers = readAnswers();
  document.querySelectorAll(".guess-card").forEach((card) => {
    const question = card.dataset.question;
    const saved = answers[question];
    card.querySelectorAll(".guess-choice").forEach((button) => {
      button.addEventListener("click", () => {
        if (readAnswers()[question]) return;
        const choice = button.dataset.choice;
        saveAnswer(question, choice);
        renderQuizResult(card, choice);
      });
    });
    if (saved && QUESTIONS.includes(question)) {
      renderQuizResult(card, saved);
    }
  });
}

function rowValue(row, key) {
  return Number(row.dataset[key]);
}

function setupTable() {
  const table = document.querySelector("#loesninger");
  if (!table) return;
  const body = table.tBodies[0];
  const rows = [...body.rows];
  const note = document.querySelector("#sortering-note");
  const taskWrap = document.querySelector("#opgave-filtre");
  const buttons = [...document.querySelectorAll("[data-sort]")];
  const taskButtons = [...document.querySelectorAll("[data-task]")];

  function apply(mode, task) {
    const ordered = [...rows];
    if (mode === "hurtigere") {
      ordered.sort((a, b) => rowValue(a, "speed") - rowValue(b, "speed") || rowValue(a, "order") - rowValue(b, "order"));
    } else if (mode === "billigere") {
      ordered.sort((a, b) => {
        const group = Number(a.dataset.priceGroup) - Number(b.dataset.priceGroup);
        if (group) return group;
        return rowValue(a, "price") - rowValue(b, "price") || rowValue(a, "order") - rowValue(b, "order");
      });
    } else {
      ordered.sort((a, b) => rowValue(a, "order") - rowValue(b, "order"));
    }
    ordered.forEach((row) => body.appendChild(row));
    rows.forEach((row) => {
      const tasks = row.dataset.tasks.split("|");
      row.hidden = mode === "bedre" && task && !tasks.includes(task);
    });
    buttons.forEach((button) => {
      const on = button.dataset.sort === mode;
      button.classList.toggle("is-active", on);
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
    taskWrap.hidden = mode !== "bedre";
    taskButtons.forEach((button) => {
      const on = mode === "bedre" && button.dataset.task === task;
      button.classList.toggle("is-active", on);
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
    if (mode === "hurtigere") {
      note.textContent = "Sorteret efter korteste byggetid, når investeringsbeslutningen er taget. Planlægning, tilladelser og nettilslutning kommer oveni.";
    } else if (mode === "billigere") {
      note.textContent = "Øverst: laveste pris for elproduktion. Lagring, varme, brint og gasbrændselsceller står for sig, fordi de ikke er samme ydelse eller ikke har en aktuel sammenlignelig pris.";
    } else if (mode === "bedre") {
      note.textContent = task ? "Viser de løsninger, der passer til opgaven: " + task + "." : "Vælg en opgave for at se, hvilke løsninger der passer.";
    } else {
      note.textContent = "Alle ni løsninger, i den rækkefølge de er beskrevet.";
    }
  }

  buttons.forEach((button) => {
    button.addEventListener("click", () => apply(button.dataset.sort, ""));
  });
  taskButtons.forEach((button) => {
    button.addEventListener("click", () => apply("bedre", button.dataset.task));
  });
  apply("alle", "");
}

setupPoll();
setupTable();
