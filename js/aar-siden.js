(function () {
  var nodes = document.querySelectorAll("[data-years-since]");
  if (!nodes.length) return;
  var year = new Date().getFullYear();
  nodes.forEach(function (node) {
    var since = Number(node.getAttribute("data-years-since"));
    if (!since || year < since) return;
    node.textContent = String(year - since);
  });
})();
