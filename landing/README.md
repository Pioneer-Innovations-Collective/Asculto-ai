# Asculto Landing Page

Zero-build static landing page for **Asculto** (Part of Medi-AI Connect · Pioneer Innovations Collective), designed for $0/month hosting with built-in lead capture.

**Live:** https://asculto-landing.pages.dev/ (Cloudflare Pages, HTTPS). The current production deployment is a direct/ad-hoc Pages deployment; keep `landing/` as the source of truth and redeploy after merging landing changes.

## Visual Assets

- `assets/diagrams/` contains Asculto-branded SVG diagrams for the audio encoder/token narrative architecture and federated/sovereign deployment model.
- `assets/screenshots/*.webp` are compressed landing copies of current product or research evidence; do not reintroduce legacy CardioSense walkthrough screenshots.
- Regenerate the duplicate-aware benchmark chart with `python scripts/make_landing_benchmark.py` from the repository root.

## Free Hosting Options

1. **GitHub Pages (automatic on merge to `main`):**
   - Enable GitHub Pages in repo Settings -> Pages -> Source: **GitHub Actions**.
   - `.github/workflows/deploy-landing.yml` publishes `landing/` automatically to `https://tnzr.github.io/Asculto-ai/`.
2. **Cloudflare Pages (recommended for server-side lead routing):**
   - Connect `Tnzr/Asculto-ai` with root directory `landing` and empty build command (output directory `.`).
   - `functions/api/lead.js` handles `POST /api/lead` and forwards server-side to `https://pioneerinnovations.org/api/contact` with `project: "asculto"` and UTM attribution.
3. **Vercel (free hobby tier):**
   - Import `Tnzr/Asculto-ai` with root directory `landing` (framework preset: Other).
   - `api/lead.js` serves `POST /api/lead` with the same server-side forwarding.

## Lead Capture Routing

- On Cloudflare Pages or Vercel: `POST /api/lead` validates the payload, checks the honeypot, and forwards server-side to `https://pioneerinnovations.org/api/contact` (`project: "asculto"`), delivering directly to `b.garcia@pioneerinnovations.org` and Pioneer's `contact_messages` store.
- On static-only hosts (GitHub Pages): falls back automatically to FormSubmit AJAX (`b.garcia@pioneerinnovations.org`) with a pre-filled `mailto:` fallback link if offline.
