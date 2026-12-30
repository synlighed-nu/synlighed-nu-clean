(function () {
  function startFilm(frame) {
    var video = frame.querySelector("video");
    if (!video || frame.classList.contains("is-started")) return;
    frame.classList.add("is-started");
    video.controls = true;
    video.setAttribute("controls", "");
    var playAttempt = video.play();
    if (playAttempt && typeof playAttempt.catch === "function") {
      playAttempt.catch(function () {
        frame.classList.remove("is-started");
        video.controls = false;
        video.removeAttribute("controls");
      });
    }
  }

  document.querySelectorAll(".film-frame").forEach(function (frame) {
    var video = frame.querySelector("video");
    var button = frame.querySelector(".film-play");
    if (!video || !button) return;

    button.addEventListener("click", function (event) {
      event.preventDefault();
      event.stopPropagation();
      startFilm(frame);
    });

    video.addEventListener("click", function () {
      if (!frame.classList.contains("is-started")) startFilm(frame);
    });
  });
})();
