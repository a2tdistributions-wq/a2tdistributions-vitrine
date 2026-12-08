// Note et nombre d'avis Google d'A2T mis à jour automatiquement (lus chaque jour chez Google par a2tdistributions.com/avis-google.php).
// Les valeurs écrites dans la page ne servent que de secours si le serveur ne répond pas.
(function () {
  if (!document.querySelector("[data-avis-note],[data-avis-nombre],[data-avis-laisser]")) return;
  fetch("https://a2tdistributions.com/avis-google.php").then(function (r) { return r.json(); }).then(function (d) {
    if (!d || !d.ok || !d.nombre) return;
    var note = Number(d.note).toLocaleString("fr-FR", { minimumFractionDigits: 1, maximumFractionDigits: 1 });
    document.querySelectorAll("[data-avis-note]").forEach(function (e) { e.textContent = note; });
    document.querySelectorAll("[data-avis-nombre]").forEach(function (e) { e.textContent = d.nombre; });
    document.querySelectorAll("[data-avis-laisser]").forEach(function (e) { e.href = d.laisser; });
  }).catch(function () {});
})();
