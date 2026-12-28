/* Lab Analysis page. Practice Better package links from Xenia, name and price checked Dec 27 2026. */
const LINKS = {
  blood: "https://yourfunctionalhealth.practicebetter.io/#/676b27ed8c3ca2f0337fe9ad/bookings?p=6b318541073e53ca25e39960&step=package",
  1: "https://l.bttr.to/oedpJ", 2: "https://l.bttr.to/yLeHP", 3: "https://l.bttr.to/bT2Tm", 4: "https://l.bttr.to/Gaman", 5: "https://l.bttr.to/68Bhl"   // functional medicine labs, by number of tests
};
window.PAGE = {
  photos: {
    hero:    "https://images.unsplash.com/photo-1557316655-8715fdecd2d1?auto=format&fit=crop&q=80&w=1800", // mountain lake (Neil Thomas)
    labTrends:   "/images/lab-portal-trends.webp",   // lab portal demo, fictional patient
    labDetailed: "/images/lab-portal-detailed.webp", // lab portal demo, fictional patient
    closing: "https://images.unsplash.com/photo-1578321512768-d29c528f41cc?auto=format&fit=crop&q=80&w=1800"  // field at golden hour (Hayden Scott)
  }
};
document.addEventListener("DOMContentLoaded", () => {
  const point = (a, url) => { if (url) { a.href = url; a.target = "_blank"; a.rel = "noopener"; } else a.dataset.need = "link"; };
  document.querySelectorAll("#laBlood,#laFm").forEach(a => a.addEventListener("click", e => { if (a.dataset.need) e.preventDefault(); }));
  point(document.getElementById("laBlood"), LINKS.blood);
  const fm = document.getElementById("laFm");
  const pick = () => {
    const r = document.querySelector("[name=tests]:checked"), n = r.value, price = "$" + r.dataset.price;
    document.getElementById("laPrice").textContent = price;
    fm.textContent = `Get ${n} test${n === "1" ? "" : "s"} analyzed: ${price}`;
    point(fm, LINKS[n]);
  };
  document.querySelectorAll("[name=tests]").forEach(r => r.addEventListener("change", pick));
  pick();
});
