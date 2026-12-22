(function () {
  // Highlight the section being read in the page contents
  const secs = [...document.querySelectorAll(".sec[id]")];
  const tocLinks = [...document.querySelectorAll(".toc a, .side .secs a")];
  const activate = (sec) => {
    tocLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + sec.id));
  };
  if (secs.length && tocLinks.length) {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) activate(e.target); });
    }, { rootMargin: "-30% 0px -65% 0px" });
    secs.forEach((s) => obs.observe(s));
    activate(secs[0]);
  }

  const side = document.getElementById("side");
  if (!side) return;
  // Bring the open lecture into view in the course list
  const open = side.querySelector(".open");
  if (open.offsetTop + open.offsetHeight > side.clientHeight) side.scrollTop = open.offsetTop - 120;

  // Phones: the course list is a drawer
  const btn = document.querySelector(".menu-btn");
  const toggle = (on) => {
    document.body.classList.toggle("nav-open", on);
    btn.setAttribute("aria-expanded", on);
    btn.textContent = on ? "关闭" : "目录";
  };
  btn.addEventListener("click", (e) => { e.stopPropagation(); toggle(!document.body.classList.contains("nav-open")); });
  side.addEventListener("click", (e) => { e.stopPropagation(); if (e.target.closest(".secs a")) toggle(false); });
  document.addEventListener("click", () => toggle(false));
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") toggle(false); });
})();
