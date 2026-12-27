/* Lab Analysis page. Paste the Practice Better links here; the page must not go live while any is empty. */
const LINKS = {
  blood: "",
  1: "", 2: "", 3: "", 4: "", 5: ""   // functional medicine labs, by number of tests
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
