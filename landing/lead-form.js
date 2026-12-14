(() => {
  const CONTACT_EMAIL = "b.garcia@pioneerinnovations.org";
  const UTM_KEYS = [
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_term",
    "utm_content",
    "utm_id",
    "utm_source_platform",
  ];

  function collectUtms() {
    const params = new URLSearchParams(window.location.search);
    const out = {};
    for (const key of UTM_KEYS) {
      const val = params.get(key);
      if (val && val.trim()) out[key] = val.trim().slice(0, 120);
    }
    return out;
  }

  function buildMailtoHref(payload, ventureName) {
    const subject = `[${ventureName}] ${payload.interest}: ${payload.name}`;
    const body = [
      `Name: ${payload.name}`,
      `Email: ${payload.email}`,
      payload.organization ? `Organization: ${payload.organization}` : "",
      `Interest: ${payload.interest}`,
      `Project: ${payload.project}`,
      "",
      payload.message,
    ]
      .filter(Boolean)
      .join("\n");
    return `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  }

  async function postLead(payload, ventureName) {
    // Primary path: same-origin serverless function (Cloudflare Pages / Vercel)
    // which forwards server-side to pioneerinnovations.org/api/contact.
    try {
      const res = await fetch("/api/lead", {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(payload),
      });
      if (res.ok) {
        const data = await res.json().catch(() => ({}));
        if (data && ("stored" in data || "emailed" in data) && !data.stored && !data.emailed) {
          return { ok: false, message: "Lead delivery could not be confirmed." };
        }
        return { ok: true, transport: "api" };
      }
      if (res.status !== 404 && res.status !== 405) {
        const err = await res.json().catch(() => ({}));
        return { ok: false, message: err.error || "Could not submit your inquiry." };
      }
    } catch (_) {
      // Fall through to static-host fallback.
    }

    // Static-host fallback (e.g. GitHub Pages): free FormSubmit AJAX endpoint.
    const formSubmitPayload = {
      name: payload.name,
      email: payload.email,
      organization: payload.organization || "Not specified",
      interest: payload.interest,
      project: payload.project,
      message: payload.message,
      _subject: `[${ventureName} Landing] ${payload.interest}: ${payload.name}`,
      _template: "table",
      _honey: payload.website || "",
      ...payload.utms,
    };
    const res = await fetch(`https://formsubmit.co/ajax/${CONTACT_EMAIL}`, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(formSubmitPayload),
    });
    if (res.ok) return { ok: true, transport: "formsubmit" };
    return { ok: false, message: "Could not deliver right now." };
  }

  const form = document.getElementById("lead-form");
  const statusEl = document.getElementById("lead-status");
  const submitBtn = document.getElementById("lead-submit");

  if (form && statusEl && submitBtn) {
    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      statusEl.className = "form-status";
      statusEl.textContent = "";

      const data = new FormData(form);
      const payload = {
        name: String(data.get("name") || "").trim(),
        email: String(data.get("email") || "").trim(),
        organization: String(data.get("organization") || "").trim(),
        interest: String(data.get("interest") || "Other").trim(),
        message: String(data.get("message") || "").trim(),
        website: String(data.get("website") || "").trim(),
        project: form.dataset.project || "general",
        utms: collectUtms(),
      };
      const ventureName = form.dataset.ventureName || "Pioneer Innovations";

      if (!payload.name || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(payload.email) || !payload.message) {
        statusEl.className = "form-status err";
        statusEl.textContent = "Please enter your name, a valid email address, and a short message.";
        return;
      }

      const defaultLabel = submitBtn.textContent;
      submitBtn.disabled = true;
      submitBtn.textContent = "Sending...";

      try {
        const result = await postLead(payload, ventureName);
        if (result.ok) {
          statusEl.className = "form-status ok";
          statusEl.textContent = "Thank you. Your inquiry has been sent to the Pioneer Innovations team.";
          form.reset();
        } else {
          const href = buildMailtoHref(payload, ventureName);
          statusEl.className = "form-status err";
          statusEl.innerHTML = `${result.message} You can also <a href="${href}">send it directly by email</a>.`;
        }
      } catch (_) {
        const href = buildMailtoHref(payload, ventureName);
        statusEl.className = "form-status err";
        statusEl.innerHTML = `Network error while sending. You can <a href="${href}">open your email client instead</a>.`;
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = defaultLabel;
      }
    });
  }

  // Screenshot lightbox
  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightbox-img");
  const lightboxClose = document.getElementById("lightbox-close");
  if (lightbox && lightboxImg && lightboxClose) {
    let activeImage = null;
    const open = (img) => {
      activeImage = img;
      lightboxImg.src = img.src;
      lightboxImg.alt = img.alt;
      lightbox.classList.toggle("diagram-lightbox", img.src.endsWith(".svg"));
      lightbox.hidden = false;
      lightboxClose.focus();
    };
    document.querySelectorAll(".zoomable").forEach((img) => {
      img.setAttribute("tabindex", "0");
      img.setAttribute("role", "button");
      img.addEventListener("click", () => open(img));
      img.addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") {
          e.preventDefault();
          open(img);
        }
      });
    });
    const close = () => {
      lightbox.hidden = true;
      lightbox.classList.remove("diagram-lightbox");
      lightboxImg.src = "";
      if (activeImage) {
        activeImage.focus();
        activeImage = null;
      }
    };
    lightboxClose.addEventListener("click", close);
    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) close();
    });
    lightbox.addEventListener("keydown", (e) => {
      if (e.key === "Tab") {
        e.preventDefault();
        lightboxClose.focus();
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !lightbox.hidden) close();
    });
  }
})();
