/* Booking page: the two tiles open one list at a time. /book-appointment-practice-better#new and /book-appointment-practice-better#returning open that list directly. */
window.PAGE = { photos: {} };
document.addEventListener("DOMContentLoaded", () => {
  const tiles = [...document.querySelectorAll(".bk-tile")];
  const show = (id, scroll) => {
    tiles.forEach(t => {
      const on = t.getAttribute("aria-controls") === id;
      t.setAttribute("aria-expanded", on);
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    });
    if (id && scroll) document.getElementById(id + "-tile").scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  };
  tiles.forEach(t => t.addEventListener("click", () => {
    const id = t.getAttribute("aria-controls"), open = t.getAttribute("aria-expanded") === "true";
    show(open ? null : id, !open);
  }));
  const fromHash = () => { const id = location.hash.slice(1); if (id === "new" || id === "returning") show(id, true); };
  addEventListener("hashchange", fromHash); fromHash();
});
