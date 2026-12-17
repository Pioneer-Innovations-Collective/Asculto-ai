# Multimodal Auscultation Data & Hardware Strategy

Evidence scan dated **2026-12-17**. Asculto remains an educational/research prototype: nothing here is a clinical validation claim, regulatory determination, or legal opinion.

## Executive answer

- **No public dataset currently solves the full target:** real-patient auscultation audio + reliable chest-placement labels + linked health records or clinician notes. The best open combination is placement-aware structured datasets; the closest report-linked dataset, HSDreport, is not publicly downloadable.
- **Best immediate acquisitions:** CirCor, SPRSound, HF_Lung_V1, ICBHI, KAUH chest-wall lung sounds, and RespiratoryDatabase@TR. They improve real-patient diversity, placement conditioning, and structured labels, but none provides real doctor notes.
- **MSCAD is the strongest multimodal licensing target** because it combines cardiac/pulmonary locations with vitals in CSV/FHIR, but it is restricted to non-commercial use under CC BY-NC-SA 4.0 unless a separate partnership/license is negotiated.
- **CaReSound is useful as an audio-QA benchmark layer, not as a data source of clinical notes.** Its QA pairs are LLM-generated from metadata, and the Hugging Face repository contains CSV/QA files rather than the audio itself.
- **Thinklabs One is the most practical first hardware-validation target** because it exposes a standard 3.5 mm line-level output and does not require a proprietary SDK for capture. Eko is strategically attractive but commercially gated through Eko Connect. Smartphone-only capture is a fallback, not validation-grade input.
- **Amazon Associates should not be prioritized.** Realistic stethoscope commissions are roughly 1–3% ($4–$12 on a $400 device), not 10%. Affiliate links may dilute research trust and create disclosure/compliance overhead for little revenue.

## Dataset acquisition matrix

| Rank | Resource | Why valuable | Placement labels | Clinical metadata / notes | Access & license | Main caveat |
|---:|---|---|---|---|---|---|
| 1 | [CirCor DigiScope v1.0.3](https://physionet.org/content/circor-heart-sound/1.0.3/) | Largest public pediatric heart-sound dataset found: 5,272 recordings, 1,568 subjects, >33.5 h; detailed murmur and S1/S2 annotations | Four main valve locations (`AV`, `PV`, `TV`, `MV`) plus `Phc` | Age band, sex, height, weight, pregnancy status, murmur characteristics, Normal/Abnormal outcome; no doctor notes | Public download verified; [ODC-By v1.0](https://physionet.org/content/circor-heart-sound/view-license/1.0.3/) | Pediatric only; structured annotations rather than notes |
| 2 | [SPRSound](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound) | Open pediatric respiratory dataset: 2,683 records and 9,089 events from 292 participants | Filenames encode left/right posterior/lateral; later challenges add p5–p8 | Age and gender in filenames; record-level Normal/CAS/DAS/Poor Quality; event-level wheeze, rhonchi, stridor, crackles; no notes | CC BY 4.0 | Pediatric respiratory only; no clinical notes |
| 3 | [HF_Lung_V1](https://gitlab.com/techsupportHF/HF_Lung_V1) | Large respiratory label volume: 9,765 15-second files; inhalation/exhalation and adventitious-sound labels | HF-Type-1 multichannel filenames encode eight locations; uncertain for all sources | TSECC metadata missing; 18 RCW/RCC residents mechanically ventilated; no notes | CC BY 4.0 | Metadata gaps and ventilator-heavy source limit generalization |
| 4 | [ICBHI 2017](https://bhichallenge.med.auth.gr/ICBHI_2017_Challenge) | Standard respiratory benchmark: 920 samples, 126 subjects, 6,898 cycles annotated for crackles/wheezes | Filenames encode trachea, anterior/posterior/lateral left/right | Participant ID, age, sex, adult BMI or child weight/height; diagnosis file; no notes | Officially “freely available for research”; license unclear. A Harvard mirror says CC0 but is not the original licensor | License ambiguity must be resolved before commercial training or redistribution |
| 5 | [KAUH chest-wall lung sounds](https://data.mendeley.com/datasets/jwyy9np4gv/3) | Small but metadata-rich clinical lung dataset; verified annotation columns directly | Specialist-determined chest-wall vantage point; bell/diaphragm/extended filter variants | Age, gender, location, sound type, diagnosis; no notes | Mendeley API verifies CC BY 4.0 | Only 112 patients; no notes |
| 6 | [RespiratoryDatabase@TR](https://data.mendeley.com/datasets/p9z4h98s6j/1) | COPD severity dataset with multimodal clinical variables | 12-channel lung sounds; exact sites require dataset inspection | COPD0–COPD4; reported chest X-rays, spirometry/PFT variables, St George questionnaire, pulmonologist validation; no notes | Mendeley API verifies CC BY 4.0 | COPD-focused; not a general auscultation corpus |
| 7 | [MSCAD](https://zenodo.org/records/7857970) | Strongest multimodal fit: 18,497 recordings in 1,875 encounters with 1,333 patients plus 4,547 additional recordings | Pulmonary bronchus/basal/apical locations and cardiac valve locations | Heart rate, blood pressure, SpO2, temperature in CSV and HL7 FHIR; no notes stated | Restricted access; non-commercial only; CC BY-NC-SA 4.0 | Commercial use requires separate partnership/license |
| 8 | [HSDreport](https://aclanthology.org/2024.findings-emnlp.664/) | Closest publicized analogue to clinician documentation: 2,275 pediatric heart recordings paired with echocardiography reports | Five sites: aortic, pulmonic, Erb’s point, tricuspid, mitral | Natural-language echocardiography reports | No public download/license found | Partnership/contact-authors only |
| 9 | [CaReSound](https://huggingface.co/datasets/tsnngw/CaReSound) | Useful multimodal QA benchmark across ICBHI, KAUH, CirCor, ZCH, and SPR | Auscultation-zone metadata inherited from sources | Diagnosis/demographics/sound types; QA generated by LLMs from metadata | HF metadata says Apache-2.0, but repo contains QA CSVs only; upstream audio licenses govern | Not real doctor notes; does not solve audio acquisition |
| 10 | [PhysioNet/CinC 2016](https://physionet.org/content/challenge-2016/1.0.0/) | Useful heart-sound pretraining/robustness baseline: 3,126 training recordings | Multiple body locations, inconsistent across contributing databases | Mostly normal/abnormal and recording metadata; no notes | ODC-By v1.0 | Weak for placement-conditioned modeling |
| 11 | [ZCHSound](https://github.com/WeiJieOvO/ZCHSound-Dataset) | Pediatric congenital-heart-disease dataset: 1,259 participants, expert-confirmed diagnoses, clean/noisy sets | Not yet verified | Echo images and final diagnoses per paper; no notes stated | Primary access/license terms not verified | Treat as unresolved until project terms are confirmed |
| 12 | [HLS-CMDS](https://zenodo.org/records/15376628) | Current controlled benchmark; useful for pipeline, source separation, and placement-aware manikin evaluation | Manikin heart/lung landmarks | Sound type, gender mode, source relationships; no patients | CC BY 4.0 | Manikin data; not evidence of real-patient performance |

### Model-training implications

1. Use HLS-CMDS as the controlled benchmark and demo dataset, not as evidence of clinical or real-world performance.
2. Build a harmonized dataset manifest with `subject_id`, `recording_id`, `source_dataset`, `body_location`, `device`, `filter/mode`, `sample_rate`, `labels`, `demographics`, `license`, and `split_group`.
3. Preserve duplicate-aware group splitting by subject and recording family. Cross-dataset evaluation should be held out by dataset/site to measure domain shift honestly.
4. Start with CC BY/ODC-By resources whose attribution requirements are clear. Keep ICBHI, ZCHSound, MSCAD, HSDreport, and CaReSound derivatives out of any commercial training pipeline until their terms are resolved.
5. Evaluate [AuscultaBase](https://github.com/applewpj/AuscultaBase) as a pretrained encoder/baseline, but treat its training corpus as license-mixed; its paper includes non-public HSDreport/XHheartSound, so Asculto should not assume those weights are safe for commercial redistribution without legal review.

## Do doctor notes exist in public auscultation data?

**Not as a complete public solution.** The scan found no openly downloadable dataset that combines real-patient auscultation audio, reliable placement labels, and full patient health records or clinician notes.

- **HSDreport** is the closest analogue because it pairs heart sounds with natural-language echocardiography reports across five body sites, but no public download or license was found.
- **CaReSound** is not clinical documentation. Its question-answer pairs are generated by LLMs from metadata and are useful for instruction tuning/benchmarking only after the upstream audio and licenses are secured.
- **MSCAD** has structured vitals/FHIR, not doctor notes, and is non-commercial restricted.
- The practical path is therefore: combine open structured datasets now, then pursue a clinical/data partnership that can provide report-linked or note-linked recordings under formal governance.

## Hardware integration matrix

| Option | Integration feasibility | Evidence / input quality | Cost & regulatory position | Strategic recommendation |
|---|---|---|---|---|
| **Thinklabs One** | High for research capture: standard 3.5 mm line output; ThinkLink smartphone connection; no proprietary SDK needed if capturing line-level audio | Up to 100x amplification; filter options including unfiltered sound; designed for recording/telemedicine; Asculto-specific quality not yet validated | Review pricing around $499–$524; Thinklabs says FDA-cleared Class II since 2004 | **Primary bench-validation candidate.** Validate line capture, placement repeatability, and noise before any compatibility claim |
| **Eko CORE 500 / Littmann CORE / Eko Connect** | Hardware uses Eko app/Bluetooth; direct product integration requires commercially gated [Eko Connect SDK/API](https://www.ekohealth.com/pages/telehealth-integrations) | Up to 40x amplification and active noise cancellation; CORE 500 adds 3-lead ECG/display; AI restrictions vary by feature and user | CORE 500 listed at $369 sale/$449; Littmann CORE $379–$399; FDA-cleared hardware per vendor/product pages | **Strategic partnership track.** Attractive ecosystem, but do not assume self-serve raw-audio access |
| **Stemoscope PRO** | Low–moderate: Bluetooth/app recording/export; no public API found | Vendor says app can visualize/record/save/export; independent 2025 review reports smartphone workflow limitations and live-stream crashes | $249.98 sale/$299.98 list; FDA-cleared per vendor | **Exploratory only.** Useful low-cost validation candidate if export quality is acceptable, not core infrastructure |
| **Smartphone-only microphone** | Highest deployment feasibility, no extra hardware | Cardiac pilot: only 30/46 recordings (65%) interpretable; lung study: 73% quality and only fair agreement with conventional auscultation (κ=0.35) | Low cost; regulatory position unresolved | **Fallback/baseline only.** Use for education, quality-gating research, and accessibility—not validation-grade claims |
| **Sanolla VoqX** | Low: direct competitor, no public integration surface found | Vendor claims full-spectrum/infrasound capture, real-time AI, display, recording, wireless connectivity | Vendor claims FDA clearance; pricing not verified | **Monitor as a competitor**, not an integration target |
| **TytoCare** | Low for raw-audio integration; private partner channels | Remote examination platform with stethoscope capability | Enterprise platform; costs not verified | **Enterprise partner/competitor**, not a simple accessory path |

## Smartphone reality check

Smartphone-only auscultation is scientifically interesting but not reliable enough as the primary Asculto input path. The cardiac smartphone pilot achieved high classifier accuracy on interpretable recordings, but only 65% of recordings were interpretable. The larger lung feasibility study found 73% recording quality and only fair agreement with conventional auscultation. Noise, placement, contact pressure, microphone variability, and respiratory pattern all affect quality.

Asculto should therefore treat phone-mic input as:

- an accessibility and education feature;
- a source of quality-control research;
- a fallback capture mode with explicit uncertainty;
- not a substitute for a digital stethoscope in any validation or clinical-looking workflow.

## Amazon Associates assessment

**Recommendation: do not prioritize Amazon Associates now.** It can be reconsidered later as a small, clearly disclosed web-only experiment, but it is not a meaningful near-term funding engine.

Amazon’s official commission table says:

- Health & Personal Care: **1%**
- Business & Industrial Supplies: **3%**
- default “all other”: **4%**
- 10% applies to Luxury Beauty/Luxury Stores Beauty/Amazon Explore, not stethoscopes

For a $400 device, that means approximately:

| Assumed rate | Commission per sale | 25 sales/month | 100 sales/month |
|---:|---:|---:|---:|
| 1% | $4 | $100 | $400 |
| 3% | $12 | $300 | $1,200 |
| 4% | $16 | $400 | $1,600 |
| 10% | $40 | $1,000 | $4,000 — **not realistic for this category** |

Stethoscope listings appear under Industrial & Scientific or health-related categories, so the realistic expectation is roughly 1–3%, not 10%. Even at 100 sales/month — a large amount of high-intent traffic for an early research project — expected revenue is closer to hundreds or low thousands of dollars per month, before returns/category uncertainty.

Additional constraints:

- Amazon requires clear, conspicuous disclosure near affiliate links and the site statement: “As an Amazon Associate I earn from qualifying purchases.”
- Mobile-app links require an Approved Mobile Application and strict policy compliance: store-listed app, free download, accessible links, original content, no Amazon-shopping-app emulation, no price tracking/alerts, and no Amazon pages in WebViews.
- Affiliate promotion of competitor hardware can make Asculto look commercially biased, especially if the project claims devices are “tested” or “validated” before performing documented validation.
- Many buyers may prefer manufacturer/direct or authorized distributor channels; Amazon listings are not necessarily the best clinical procurement path.

**Better monetization order:** research pilots/grants → Kickstarter waitlist and campaign → direct hardware partnerships or referral/reseller agreements → optional disclosed affiliate links as a minor accessory revenue experiment.

## Recommended phased strategy

### Days 0–30 — acquire and define

1. Download and inventory CirCor, SPRSound, HF_Lung_V1, KAUH, and RespiratoryDatabase@TR; create a license/attribution manifest.
2. Resolve ICBHI licensing before use beyond research benchmarking; verify ZCHSound access/terms.
3. Contact HSDreport authors and MSCAD custodians about research/commercial licensing or partnership.
4. Acquire or borrow Thinklabs One; request Eko Connect commercial/API terms; optionally evaluate Stemoscope PRO export quality.
5. Define the bench-validation protocol before buying traffic or making claims: placement repeatability, signal-to-noise ratio, clipping, frequency response, device profile, and model-output stability.
6. Keep the public landing research-only; do not add affiliate claims or “validated hardware” language.

### Days 31–60 — validate and partner

1. Build a license-clean multimodal training/evaluation subset with explicit provenance and split groups.
2. Benchmark phone mic vs Thinklabs line capture vs any accessible Eko/Stemoscope export path using the same sound sources and placements.
3. Decide the initial hardware compatibility target from measured evidence, not marketing.
4. Pursue one partnership path: Thinklabs for open line-level capture or Eko for enterprise API access.
5. Draft Kickstarter positioning and reward economics, but do not launch until validation language, hardware readiness, and fulfilment costs are defensible.

### Days 61–90 — package and prepare

1. Publish an internal dataset card and hardware-validation report.
2. Add non-affiliate hardware compatibility documentation first; consider affiliate links only after real validation and legal/compliance review.
3. Secure at least one written partnership, API, or data-access path.
4. Use the landing page primarily to build the research/Kickstarter waitlist, not to divert trust into low-yield affiliate clicks.
5. Reassess whether affiliate revenue is worth the trust/compliance cost using actual traffic and conversion data.

## Immediate decisions for Bryan

1. **Dataset path:** approve acquisition of CirCor, SPRSound, HF_Lung_V1, KAUH, and RespiratoryDatabase@TR; start HSDreport/MSCAD outreach; keep ICBHI/ZCHSound/CaReSound out of commercial training until terms are resolved.
2. **Hardware path:** approve Thinklabs One bench validation and an Eko Connect inquiry; keep smartphone-only as fallback and do not claim third-party hardware compatibility yet.
3. **Monetization path:** defer Amazon Associates and Kickstarter launch. Build the research audience, validation evidence, and direct partnership path first.
