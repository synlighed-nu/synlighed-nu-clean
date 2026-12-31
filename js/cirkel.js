(function () {
  Array.prototype.forEach.call(document.querySelectorAll("[data-donut]"), initDonut);

  function initDonut(root) {
    var svg = root.querySelector("svg");
    var readout = root.querySelector(".share-readout");
    var buttons = Array.prototype.slice.call(root.querySelectorAll(".share-legend button"));
    var center = root.querySelector(".share-center");
    var status = root.querySelector(".share-center-status");
    var valueText = center && center.querySelector(".share-center-value");
    var shortText = center && center.querySelector(".share-center-short");
    var shareText = center && center.querySelector(".share-center-share");
    if (!svg || !readout || !buttons.length) return;

    var total = buttons.reduce(function (sum, button) {
      return sum + Number(button.getAttribute("data-value"));
    }, 0);
    var radius = 15.9155;
    var cursor = 0;
    var selected = -1;
    var totalLabel = root.getAttribute("data-center-label") || "";
    var totalAria = root.getAttribute("data-center-aria") || totalLabel;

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
      path.setAttribute("aria-pressed", "false");
      path.setAttribute("aria-label", button.getAttribute("data-label") || button.textContent.trim());
      path.dataset.index = String(index);
      svg.appendChild(path);
    });

    if (center) svg.appendChild(center);

    function setLine(node, text, y, size) {
      if (!node) return;
      node.textContent = text || "";
      node.setAttribute("y", String(y));
      node.setAttribute("font-size", String(size));
    }

    function fitCenter() {
      if (!center) return;
      var lines = [valueText, shortText, shareText].filter(function (node) {
        return node && node.textContent;
      });
      var limit = 20.4;
      lines.forEach(function (node) {
        var size = Number(node.getAttribute("font-size")) || 2;
        while (size > 1.15 && node.getBBox().width > limit) {
          size -= 0.08;
          node.setAttribute("font-size", String(size));
        }
      });
    }

    function announce(text) {
      if (status) status.textContent = text;
      if (center) center.setAttribute("aria-label", text);
    }

    function paintCenter(value, shortLabel, share) {
      if (!valueText) return;
      if (!shortLabel) {
        setLine(valueText, value, 21.35, 2.35);
        setLine(shortText, "", 21.35, 1.85);
        setLine(shareText, "", 21.35, 1.7);
      } else if (!share || share === value) {
        setLine(valueText, value, 19.7, 2.15);
        setLine(shortText, shortLabel, 23.15, 1.85);
        setLine(shareText, "", 23.15, 1.7);
      } else {
        setLine(valueText, value, 18.15, 2.05);
        setLine(shortText, shortLabel, 21.35, 1.8);
        setLine(shareText, share, 24.35, 1.7);
      }
      fitCenter();
    }

    function clearSelection() {
      selected = -1;
      root.classList.remove("is-picked");
      buttons.forEach(function (item) {
        item.setAttribute("aria-pressed", "false");
      });
      Array.prototype.forEach.call(svg.querySelectorAll(".share-slice"), function (slice) {
        slice.classList.remove("is-active");
        slice.setAttribute("aria-pressed", "false");
      });
      if (center) {
        center.classList.remove("is-active");
        center.setAttribute("aria-pressed", "false");
      }
    }

    function show(index) {
      var button = buttons[index];
      if (!button) return;
      if (selected === index) {
        showTotal();
        return;
      }
      clearSelection();
      selected = index;
      root.classList.add("is-picked");
      button.setAttribute("aria-pressed", "true");
      Array.prototype.forEach.call(svg.querySelectorAll(".share-slice"), function (slice) {
        var active = slice.dataset.index === String(index);
        slice.classList.toggle("is-active", active);
        slice.setAttribute("aria-pressed", active ? "true" : "false");
      });
      var value = button.getAttribute("data-center-value") || "";
      var shortLabel = button.getAttribute("data-center-short") || "";
      var share = button.getAttribute("data-center-share") || "";
      paintCenter(value, shortLabel, share === value ? "" : share);
      announce([value, shortLabel, share].filter(Boolean).join(", "));
      readout.innerHTML = button.getAttribute("data-detail");
    }

    function showTotal() {
      var detail = root.getAttribute("data-center-detail");
      if (!center || !detail) return;
      clearSelection();
      if (center) {
        center.classList.add("is-active");
        center.setAttribute("aria-pressed", "true");
      }
      paintCenter(totalLabel, "", "");
      announce(totalAria);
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

    readout.innerHTML = buttons[0].getAttribute("data-detail");
    buttons[0].setAttribute("aria-pressed", "true");
    Array.prototype.forEach.call(svg.querySelectorAll(".share-slice"), function (slice) {
      var active = slice.dataset.index === "0";
      slice.classList.toggle("is-active", active);
      slice.setAttribute("aria-pressed", active ? "true" : "false");
    });
    paintCenter(totalLabel, "", "");
  }
})();
