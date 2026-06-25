/*
 * SalesInsight Cloud — tableau de bord.
 * Récupère les indicateurs via l'API REST et dessine les graphiques.
 */
const euro = n => new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR", maximumFractionDigits: 0 }).format(n);

async function charger() {
  const [kpis, mois, cat, region, top] = await Promise.all([
    fetch("/api/kpis").then(r => r.json()),
    fetch("/api/revenue-by-month").then(r => r.json()),
    fetch("/api/revenue-by-category").then(r => r.json()),
    fetch("/api/revenue-by-region").then(r => r.json()),
    fetch("/api/top-products?limite=5").then(r => r.json()),
  ]);

  document.getElementById("k-ca").textContent = euro(kpis.chiffre_affaires);
  document.getElementById("k-cmd").textContent = kpis.nb_commandes.toLocaleString("fr-FR");
  document.getElementById("k-panier").textContent = euro(kpis.panier_moyen);
  document.getElementById("k-art").textContent = kpis.nb_articles_vendus.toLocaleString("fr-FR");

  // CA par mois (ligne)
  new Chart(document.getElementById("g-mois"), {
    type: "line",
    data: { labels: Object.keys(mois), datasets: [{
      data: Object.values(mois), borderColor: "#2563eb", backgroundColor: "rgba(37,99,235,.12)",
      fill: true, tension: .35, pointRadius: 3, pointBackgroundColor: "#2563eb" }] },
    options: { plugins: { legend: { display: false } },
      scales: { y: { beginAtZero: true, ticks: { callback: v => euro(v) } } } },
  });

  // Par catégorie (doughnut)
  new Chart(document.getElementById("g-cat"), {
    type: "doughnut",
    data: { labels: Object.keys(cat), datasets: [{ data: Object.values(cat),
      backgroundColor: ["#2563eb", "#0d9488", "#f59e0b", "#7c3aed", "#ef4444"], borderWidth: 0 }] },
    options: { plugins: { legend: { position: "bottom", labels: { boxWidth: 12, font: { size: 11 } } } }, cutout: "60%" },
  });

  // Par région (barres horizontales)
  new Chart(document.getElementById("g-region"), {
    type: "bar",
    data: { labels: Object.keys(region), datasets: [{ data: Object.values(region), backgroundColor: "#0d9488" }] },
    options: { indexAxis: "y", plugins: { legend: { display: false } },
      scales: { x: { beginAtZero: true, ticks: { callback: v => euro(v) } } } },
  });

  // Top produits
  document.getElementById("top").innerHTML = top.map((p, i) => `
    <tr><td><span class="rank">${i + 1}</span></td><td>${p.produit}</td>
    <td class="ca">${euro(p.chiffre_affaires)}</td><td>${p.quantite}</td></tr>`).join("");
}
charger();
