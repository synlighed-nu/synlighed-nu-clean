(function () {
  var card = document.querySelector("#gaet-forside .guess-card");
  if (!card) return;
  var key = "synlighed-energi-gaet";
  var question = card.dataset.question;
  var correct = card.dataset.correct;

  function readAnswers() {
    try {
      var parsed = JSON.parse(localStorage.getItem(key) || "{}");
      return parsed && typeof parsed === "object" ? parsed : {};
    } catch (error) {
      return {};
    }
  }

  function show(choice) {
    var result = card.querySelector(".guess-result");
    var verdict = card.querySelector(".guess-verdict");
    if (!result || !verdict) return;
    verdict.textContent = choice === correct ? "Rigtigt gættet." : "Ikke helt. Det rigtige svar er " + correct + ".";
    verdict.className = "guess-verdict " + (choice === correct ? "is-right" : "is-wrong");
    result.hidden = false;
    card.querySelectorAll(".guess-choice").forEach(function (button) {
      button.disabled = true;
      button.setAttribute("aria-pressed", button.dataset.choice === choice ? "true" : "false");
    });
  }

  card.querySelectorAll(".guess-choice").forEach(function (button) {
    button.addEventListener("click", function () {
      if (readAnswers()[question]) return;
      var answers = readAnswers();
      answers[question] = button.dataset.choice;
      localStorage.setItem(key, JSON.stringify(answers));
      show(button.dataset.choice);
    });
  });

  var saved = readAnswers()[question];
  if (saved) show(saved);
})();
