(function () {
  var players = document.querySelectorAll(".listen-player");
  if (!players.length) return;

  players.forEach(function (player) {
    bindPlayer(player);
  });

  function bindPlayer(player) {
    var audio = player.querySelector(".listen-audio");
    var button = player.querySelector(".listen-toggle");
    var seek = player.querySelector(".listen-seek");
    var currentEl = player.querySelector(".listen-current");
    var durationEl = player.querySelector(".listen-duration");
    if (!audio || !button || !seek || !currentEl || !durationEl) return;

    var seeking = false;
    var idleLabel = button.textContent;

    function formatTime(seconds) {
      if (!isFinite(seconds) || seconds < 0) return "–:––";
      var total = Math.floor(seconds);
      var mins = Math.floor(total / 60);
      var secs = total % 60;
      return mins + ":" + String(secs).padStart(2, "0");
    }

    function setButton(playing) {
      button.setAttribute("aria-pressed", playing ? "true" : "false");
      button.textContent = playing ? "Pause" : audio.ended ? "Lyt igen" : idleLabel;
    }

    function updateProgress() {
      var duration = audio.duration;
      var current = audio.currentTime || 0;
      currentEl.textContent = formatTime(current);
      if (isFinite(duration) && duration > 0) {
        durationEl.textContent = formatTime(duration);
        seek.disabled = false;
        if (!seeking) seek.value = String(Math.round((current / duration) * 1000));
        seek.setAttribute("aria-valuetext", formatTime(current) + " af " + formatTime(duration));
      }
    }

    function pauseFilms() {
      document.querySelectorAll("video").forEach(function (video) {
        if (!video.paused) video.pause();
      });
    }

    function pauseOtherPlayers() {
      document.querySelectorAll(".listen-audio").forEach(function (other) {
        if (other !== audio && !other.paused) other.pause();
      });
    }

    button.addEventListener("click", function () {
      if (audio.paused) {
        pauseFilms();
        pauseOtherPlayers();
        var playAttempt = audio.play();
        if (playAttempt && typeof playAttempt.catch === "function") {
          playAttempt.catch(function () {
            setButton(false);
          });
        }
      } else {
        audio.pause();
      }
    });

    seek.addEventListener("pointerdown", function () {
      seeking = true;
    });
    seek.addEventListener("pointerup", function () {
      seeking = false;
      updateProgress();
    });
    seek.addEventListener("input", function () {
      var duration = audio.duration;
      if (!isFinite(duration) || duration <= 0) return;
      audio.currentTime = (Number(seek.value) / 1000) * duration;
      updateProgress();
    });

    audio.addEventListener("play", function () {
      setButton(true);
    });
    audio.addEventListener("pause", function () {
      setButton(false);
    });
    audio.addEventListener("ended", function () {
      setButton(false);
      updateProgress();
    });
    audio.addEventListener("timeupdate", updateProgress);
    audio.addEventListener("loadedmetadata", updateProgress);
    audio.addEventListener("durationchange", updateProgress);
    audio.addEventListener("error", function () {
      button.disabled = true;
      button.textContent = "Oplæsningen kunne ikke hentes";
      seek.disabled = true;
    });

    document.querySelectorAll("video").forEach(function (video) {
      video.addEventListener("play", function () {
        if (!audio.paused) audio.pause();
      });
    });
  }
})();
