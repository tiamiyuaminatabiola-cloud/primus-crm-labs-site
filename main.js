// Primus CRM Labs site behaviour
(function () {
  // GoHighLevel lead form ID (from Sites > Forms). Leave empty to hide the form.
  var GHL_FORM_ID = "aHrvIsn4Cw2rqWOmDyKt";

  // Mobile menu
  var toggle = document.querySelector(".nav__toggle");
  var menu = document.getElementById("mobile-menu");
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      var open = menu.hasAttribute("hidden");
      if (open) menu.removeAttribute("hidden"); else menu.setAttribute("hidden", "");
      toggle.setAttribute("aria-expanded", String(open));
    });
    menu.querySelectorAll("a").forEach(function (a) {
      a.addEventListener("click", function () {
        menu.setAttribute("hidden", "");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // Review lightbox
  var box = document.querySelector(".lightbox");
  if (box && typeof box.showModal === "function") {
    var img = box.querySelector("img");
    document.querySelectorAll(".review").forEach(function (btn) {
      btn.addEventListener("click", function () {
        img.src = btn.dataset.full;
        img.alt = btn.querySelector("img").alt;
        box.showModal();
      });
    });
    box.querySelector(".lightbox__close").addEventListener("click", function () { box.close(); });
    box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  }

  // Lead form embed
  var holder = document.getElementById("lead-form");
  if (holder) {
    if (GHL_FORM_ID) {
      var f = document.createElement("iframe");
      f.src = "https://api.leadconnectorhq.com/widget/form/" + GHL_FORM_ID;
      f.title = "Contact Primus CRM Labs";
      f.id = "inline-" + GHL_FORM_ID;
      f.setAttribute("data-layout", "{'id':'INLINE'}");
      f.setAttribute("data-form-id", GHL_FORM_ID);
      f.setAttribute("data-height", "900");
      f.style.cssText = "width:100%;height:900px;border:none;border-radius:12px";
      holder.appendChild(f);
    } else {
      holder.remove();
    }
  }

  // Only autoplay nothing; pause other videos when one plays
  var vids = document.querySelectorAll("video");
  vids.forEach(function (v) {
    v.addEventListener("play", function () {
      vids.forEach(function (o) { if (o !== v) o.pause(); });
    });
  });

  // Work page filters
  var wf = document.querySelectorAll(".wf__btn");
  wf.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.getAttribute("data-filter");
      wf.forEach(function (o) { var on = o === b; o.classList.toggle("is-active", on); o.setAttribute("aria-pressed", on ? "true" : "false"); });
      document.querySelectorAll("#work-grid .wk").forEach(function (c) {
        c.hidden = !(f === "all" || c.getAttribute("data-cat") === f);
      });
    });
  });

  // WhatsApp chat widget
  var waBtn = document.getElementById("wa-btn"), waCard = document.getElementById("wa-card"), waClose = document.getElementById("wa-close");
  if (waBtn && waCard) {
    var setWa = function (open) { waCard.hidden = !open; waBtn.setAttribute("aria-expanded", open ? "true" : "false"); };
    waBtn.addEventListener("click", function () { setWa(waCard.hidden); });
    waClose.addEventListener("click", function () { setWa(false); waBtn.focus(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !waCard.hidden) setWa(false); });
  }

  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
