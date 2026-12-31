(function () {
  Array.prototype.forEach.call(document.querySelectorAll("[data-donut]"), initDonut);

  function initDonut(root) {
    var svg = root.querySelector("svg");
    var readout = root.querySelector(".share-readout");
    var buttons = Array.prototype.slice.call(root.querySelectorAll(".share-legend button"));
    var center = root.querySelector(".share-center");
    if (!svg || !readout || !buttons.length) return;

    var total = buttons.reduce(function (sum, button) {
      return sum + Number(button.getAttribute("data-value"));
    }, 0);
    var radius = 15.9155;
    var cursor = 0;

    function polar(angle) {
      var radians = ((angle - 90) * Math.PI) / 180;
      return {
        x: 21 + radius * Math.cos(radians),
        y: 21 + radius * Math.sin(radians),
      };
    }

    function arcPath(start, end) {
      var from = polar(start);
      var to = polar(end);
      var large = end - start > 180 ? 1 : 0;
      return [
        "M", from.x, from.y,
        "A", radius, radius, 0, large, 1, to.x, to.y,
      ].join(" ");
    }

    buttons.forEach(function (button, index) {
      var value = Number(button.getAttribute("data-value"));
      var sweep = total ? (value / total) * 360 : 0;
      var start = cursor;
      var end = cursor + sweep;
      cursor = end;
      if (sweep <= 0) return;

      var path = document.createElementNS("http://www.w3.org/2000/svg", "path");
      path.setAttribute("d", arcPath(start, end === 360 ? 359.99 : end));
      path.setAttribute("fill", "none");
      path.setAttribute("stroke", button.getAttribute("data-color"));
      path.setAttribute("stroke-width", "7.2");
      path.setAttribute("class", "share-slice");
      path.setAttribute("tabindex", "0");
      path.setAttribute("role", "button");
      path.setAttribute("aria-label", button.getAttribute("data-label") || button.textContent.trim());
      path.dataset.index = String(index);
      svg.appendChild(path);
    });

    if (center) svg.appendChild(center);

    function clearSelection() {
      buttons.forEach(function (item) {
        item.setAttribute("aria-pressed", "false");
      });
      Array.prototype.forEach.call(svg.querySelectorAll(".share-slice"), function (slice) {
        slice.classList.remove("is-active");
      });
      if (center) {
        center.classList.remove("is-active");
        center.setAttribute("aria-pressed", "false");
      }
    }

    function show(index) {
      var button = buttons[index];
      if (!button) return;
      clearSelection();
      button.setAttribute("aria-pressed", "true");
      Array.prototype.forEach.call(svg.querySelectorAll(".share-slice"), function (slice) {
        slice.classList.toggle("is-active", slice.dataset.index === String(index));
      });
      readout.innerHTML = button.getAttribute("data-detail");
    }

    function showTotal() {
      var detail = root.getAttribute("data-center-detail");
      if (!center || !detail) return;
      clearSelection();
      center.classList.add("is-active");
      center.setAttribute("aria-pressed", "true");
      readout.innerHTML = detail;
    }

    function indexFromEvent(event) {
      var slice = event.target.closest(".share-slice");
      if (slice) return Number(slice.dataset.index);
      var button = event.target.closest(".share-legend button");
      if (button) return buttons.indexOf(button);
      return -1;
    }

    function isCenterEvent(event) {
      return Boolean(center && event.target.closest(".share-center"));
    }

    root.addEventListener("click", function (event) {
      if (isCenterEvent(event)) {
        showTotal();
        return;
      }
      var index = indexFromEvent(event);
      if (index >= 0) show(index);
    });
    root.addEventListener("keydown", function (event) {
      if (event.key !== "Enter" && event.key !== " ") return;
      if (isCenterEvent(event)) {
        event.preventDefault();
        showTotal();
        return;
      }
      var index = indexFromEvent(event);
      if (index < 0) return;
      event.preventDefault();
      show(index);
    });

    show(0);
  }
})();
