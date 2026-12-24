# Asculto Test-User Readiness Audit

**Audit date:** 2026-12-23  
**Scope:** local FastAPI app, model artifacts, deployment readiness, legal/privacy posture, dataset limitations, and hardware requirements for external test users. Educational/research use only; not a medical device or diagnosis.

## 1) Executive verdict

**Current status: internal demo only — not ready for unmoderated external test users.** The branded landing is live, but it is lead capture/marketing, not the product app. The production app/API is not live. The local FastAPI app starts and educational routes render, but inference is not release-ready because no trained model heads load in the current environment.

A digital stethoscope is **not needed for T0 curated-audio UX/education or curated inference testing** because those tests use prerecorded clips. A digital stethoscope **is needed for T1 guided hardware compatibility testing whenever testers capture their own auscultation**; the program needs at least one validated device even if every tester does not own one. A digital stethoscope is **mandatory for T2 validation-grade real-world capture**. Smartphone-only input remains a fallback/baseline, not validation-grade input.

## 2) Technical audit findings

- **Landing vs. product:** `https://asculto.pioneerinnovations.org/` is live and uses the approved Asculto Health architecture, but it is not the product application.
- **Local service:** FastAPI starts; `/`, `/matrix`, `/roadmap`, and `/api/game/round` return HTTP 200. Dataset metadata `HS.csv`/`LS.csv`/`Mix.csv` exists.
- **Inference gate fails:** `/health` returns status ok with backend `torch`, but `loaded_heads` is empty and every model head reports `no checkpoints found`.
- **Graceful fallback is insufficient:** a direct `/api/analyze` test with a real HLS-CMDS WAV returned HTTP 200, zero prediction heads, and the narrative “No prediction heads were available. Ensure model checkpoints exist and the service loaded them.” That is useful in development, but external testers need a prominent pre-upload/outage state rather than a successful-looking analysis response with no predictions.
- **Missing model artifacts:** `ml/runs` contains manifests only (about 156K), no `.pt` checkpoints or `.onnx` artifacts. `ml/runs/onnx_serve/onnx_manifest.json` is absent. Deployment docs say checkpoints are not in the repo and must be exported/validated, uploaded, or baked into a worker image. The documented shipping rule is argmax agreement 1.0 and max probability deviation below 0.02.
- **Roadmap readiness:** 5/6 existing live gates pass. Passing: dataset present, SQLite writable, legal drafts present, LICENSE present, roadmap valid. Failing: all five heads load (`0 heads loaded: none`).
- **Legal/privacy:** privacy, terms, cookie, and DPA drafts exist, but the roadmap gate itself says counsel review is pending. They are not sufficient for unmoderated external test-user data collection.
- **Production status:** production app/API is not live. Landing deployment is direct/ad-hoc Cloudflare Pages. The documented production target is Cloudflare/Hono gateway + R2 + queues + Neon + ONNX inference worker/Modal; the current local PoC runs inference in-process on CPU.
- **Existing webapp scope:** upload and batch analysis, listening game, sound matrix, course/educational examples, accounts/saved exams, phone-microphone capture, and explicit manikin/not-medical-device disclaimers.
- **Data limitation:** HLS-CMDS is manikin data. It is useful for pipeline and educational demos, not real-patient validation. The prior dataset audit found no public dataset combining real-patient audio, reliable chest placement, and genuine health records/doctor notes. Best open near-term datasets are CirCor, SPRSound, HF_Lung_V1, ICBHI, KAUH, and RespiratoryDatabase@TR; HSDreport/MSCAD are partnership or restricted paths.
- **Hardware evidence:** Thinklabs One is the most practical first hardware-validation target because standard 3.5 mm line-level output does not require a proprietary SDK; reviewed pricing was approximately $499–$524. Eko is strategically attractive but raw integration is commercially gated through Eko Connect. Stemoscope PRO is exploratory. Smartphone-only input is fallback/baseline only.
- **Smartphone reality check:** the cited cardiac smartphone pilot had only 30/46 interpretable recordings (65%); the lung feasibility study had 73% recording quality and only fair agreement with conventional auscultation (kappa=0.35). Noise, placement, contact pressure, microphone variability, and respiratory pattern all affect quality.
- **Branding guardrail:** approved public branding is Asculto/Asculto Health with public modules Connect/Vision/Neuro/Node. Public copy must not imply shipping clinical products, clinical validation, or regulatory clearance.

## 3) Test-user tiers and hardware requirement

| Tier | Scope | Digital stethoscope? | Main blockers before external users |
|---|---|---|---|
| **T0A** | Curated-audio UX/education: listening game, sound matrix, course, guided playback | **No** | Hosted app, legal/privacy review for any collected data, feedback loop, smoke checks |
| **T0B** | Curated inference demo using prerecorded clips | **No** | Release-packaged model artifacts, all five heads loading, prominent failure state, hosted app/API, smoke checks |
| **T1** | Guided hardware compatibility testing where testers capture their own auscultation | **Yes** | At least one validated device or loaner kit, capture protocol, placement metadata, quality gates, consent/privacy review |
| **T2** | Validation-grade real-world capture | **Yes — mandatory** | Governance/consent and IRB determination as applicable, controlled protocol, placement labels, device metadata, clinician labels/notes where available, real-world dataset governance |

Important distinction: **the project needs a digital stethoscope before hardware validation can start, but not every test user needs to own one.** T0 can use curated audio. Early T1 can be team-operated with one Thinklabs One or equivalent bench/loaner device. Broader T1 requires loaner devices or testers who already have compatible hardware.

## 4) Updated readiness roadmap priorities

1. **Close the model-artifact gate:** export/package checkpoints or ONNX artifacts, validate `onnx_manifest.json`, and make all five heads load in a fresh deployment. Until then, external inference testing must be visibly blocked before upload.
2. **Deploy a hosted beta app/API:** the landing page is not enough. Choose the host, budget guardrails, deployment path, smoke checks, and feedback loop.
3. **Complete counsel review:** privacy/terms/cookie/DPA drafts must be reviewed before unmoderated external test-user data collection.
4. **Run T0 before hardware-dependent testing:** start with curated-audio UX/education, then curated inference once artifacts load.
5. **Acquire or borrow one validation device:** Thinklabs One is the first bench candidate; request Eko Connect terms in parallel. Do not claim compatibility before measured bench evidence.
6. **Keep T2 gated:** validation-grade capture requires a digital stethoscope, real-world governance, placement metadata, and stronger labels/notes. HLS-CMDS and smartphone-only input cannot substitute.
7. **Maintain claim boundaries:** use approved Asculto Health branding and keep all copy educational/research-only unless and until formal validation and regulatory milestones are completed.

## 5) 30/60/90-day plan

### Days 0–30 — make the beta testable

1. Export/package validated model artifacts and verify `/health` loads all five heads in a fresh environment.
2. Add or confirm a prominent pre-upload blocked state when inference heads are unavailable.
3. Choose the beta hosting path, budget guardrails, smoke checks, and feedback loop.
4. Send legal drafts for counsel review; do not start unmoderated external data collection while review is pending.
5. Confirm T0/T1/T2 scope and the hardware rule with Bryan.

### Days 31–60 — controlled T0 and hardware bench setup

1. Run a small moderated T0A curated-audio UX/education test if hosting and legal posture permit.
2. Run T0B curated inference only after release artifacts load and pass validation.
3. Acquire or borrow Thinklabs One; request Eko Connect terms; optionally evaluate Stemoscope PRO export quality.
4. Define the hardware bench protocol: placement repeatability, noise, clipping, frequency response/device profile, input quality, and model-output stability.

### Days 61–90 — guided expansion decision

1. Expand T0 only if smoke checks, feedback capture, and legal/privacy posture are stable.
2. Start team-operated T1 hardware compatibility capture after bench evidence exists.
3. Broader T1 loaner/tester-device rollout only after capture reliability and support burden are understood.
4. Keep T2 blocked until digital-stethoscope capture, governance/consent, placement labeling, and validation-data requirements are satisfied.

## 6) Immediate decisions for Bryan

1. **Approve tier rules:** T0 no stethoscope; T1 yes when testers capture their own auscultation; T2 mandatory.
2. **Choose the artifact path:** export/upload validated ONNX artifacts or bake validated artifacts into the worker/container image.
3. **Choose the beta hosting path:** production-style gateway/worker vs a clearly limited interim hosted PoC.
4. **Authorize counsel review** before unmoderated external test-user data collection.
5. **Approve hardware acquisition:** buy or borrow one Thinklabs One bench unit and send an Eko Connect inquiry.
6. **Confirm test cohort order:** moderated T0A first, T0B after artifacts, T1 after bench validation, T2 only after governance and validation-grade capture are ready.

## Appendix) Readiness gate snapshot

| Readiness area | Current measured state | Required before |
|---|---|---|
| Model artifacts | **Blocked:** no `.pt`/`.onnx` release artifacts or `onnx_manifest.json` in the audited environment; `/health` loads 0/5 heads | T0B curated inference, T1, T2, or any external inference demo |
| Hosted beta app/API | **Blocked:** branded landing is live, but production app/API is not live | Any unmoderated external test-user cohort |
| Curated educational surfaces | **Partially ready:** local `/`, `/matrix`, `/roadmap`, and `/api/game/round` return HTTP 200 | T0A after hosting, smoke checks, and privacy posture are resolved |
| Legal/privacy | **Incomplete:** drafts exist; counsel review is pending | Any unmoderated external test-user data collection |
| Hardware bench validation | **Not started:** Thinklabs One is the first practical candidate; no measured compatibility evidence yet | T1 hardware compatibility claims or tester-device rollout |
| Real-world governance | **Not started:** no validation-grade real-world capture protocol, placement labels, or linked clinical notes | T2 validation-grade capture |

**Critical path:** package and validate inference artifacts → deploy hosted beta with smoke checks → complete counsel review → run moderated T0A → run T0B only after all five heads load → bench-validate one digital stethoscope → consider team-operated T1 → keep T2 gated.
