# Asculto Landing Page

Zero-build static landing page for **Asculto** (Part of Asculto Health · Pioneer Innovations Collective), designed for $0/month hosting with built-in lead capture.

Brand architecture for public copy: **Asculto** is the master smart-health brand and the auscultation research product shown on the page; **Asculto Health** is the portfolio label; public modules are **Asculto Connect**, **Asculto Vision**, **Asculto Neuro**, and **Asculto Node**. Use “AI” descriptively, not as a brand suffix. Legacy repository or research codenames may remain only as internal provenance, not public-facing branding.

**Live:** https://asculto.pioneerinnovations.org/ (Cloudflare Pages, HTTPS). The legacy fallback URL is https://asculto-landing.pages.dev/. The current production deployment is a direct/ad-hoc Pages deployment; keep `landing/` as the source of truth and redeploy after merging landing changes.

## Visual Assets

- `assets/diagrams/` contains Asculto-branded SVG diagrams for the audio encoder/token narrative architecture and federated/sovereign deployment model.
- `assets/screenshots/*.webp` are compressed landing copies of current product or research evidence; do not reintroduce legacy CardioSense walkthrough screenshots.
- Regenerate the duplicate-aware benchmark chart with `python scripts/make_landing_benchmark.py` from the repository root.

## Free Hosting Options

1. **Cloudflare Pages (canonical; required for server-side lead routing):**
   - Production custom domain: `https://asculto.pioneerinnovations.org/`.
   - Connect the repository with root directory `landing` and empty build command (output directory `.`).
   - `functions/api/lead.js` handles `POST /api/lead` and forwards server-side to `https://pioneerinnovations.org/api/contact` with `project: "asculto"` and UTM attribution.
2. **GitHub Pages (optional static backup only):**
   - Canonical hosting stays on Cloudflare because GitHub Pages cannot run `functions/api/lead.js`.
   - `.github/workflows/deploy-landing.yml` is manual-only to avoid false failing deployment status while Pages is not enabled. To use the backup, first enable GitHub Pages in repo Settings -> Pages -> Source: **GitHub Actions**, then run the workflow manually.
3. **Vercel (free hobby tier):**
   - Import the repository with root directory `landing` (framework preset: Other).
   - `api/lead.js` serves `POST /api/lead` with the same server-side forwarding.

## Lead Capture Routing

- On Cloudflare Pages or Vercel: `POST /api/lead` validates the payload, checks the honeypot, and forwards server-side to `https://pioneerinnovations.org/api/contact` (`project: "asculto"`), delivering directly to `b.garcia@pioneerinnovations.org` and Pioneer's `contact_messages` store.
- On static-only hosts (GitHub Pages): falls back automatically to FormSubmit AJAX (`b.garcia@pioneerinnovations.org`) with a pre-filled `mailto:` fallback link if offline.
