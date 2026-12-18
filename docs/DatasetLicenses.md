# Dataset License Registry

Commercial-use gate for every dataset that trains, evaluates, or ships with a
Asculto model. **Rule:** a dataset enters the commercial pipeline only after a
dated sign-off below. Do not train, fine-tune, or ship weights from a dataset
marked *unverified* until it has been reviewed.

Verified against the sources listed **2026-12-17**. License verification is
not legal advice; any commercial redistribution of model weights or derived
training artifacts still needs counsel review.

| Dataset | License | Commercial use | Where used | Sign-off |
|---|---|---|---|---|
| **HLS-CMDS** | CC BY 4.0 (Zenodo [15376628](https://zenodo.org/records/15376628); DOI [10.1109/IEEEDATA.2025.3566012](https://doi.org/10.1109/IEEEDATA.2025.3566012)) | **Yes, with attribution** | All served heads (source, heart, lung) and the game audio | ✅ 2026-10-06 |
| PhysioNet/CinC 2016 | [ODC-By 1.0](https://physionet.org/content/challenge-2016/view-license/1.0.0/) | **Yes, with attribution** | Benchmarks only (not shipped) | ✅ 2026-10-06 |
| CirCor DigiScope | [ODC-By 1.0](https://physionet.org/content/circor-heart-sound/view-license/1.0.3/) | **Yes, with attribution** | Benchmarks only (not shipped) | ✅ 2026-12-17 |
| SPRSound | [CC BY 4.0](https://github.com/SJTU-YONGFU-RESEARCH-GRP/SPRSound) | **Candidate: yes, with attribution; review before shipping weights** | Not used | ⚠️ license verified 2026-12-17 |
| HF_Lung_V1 | [CC BY 4.0](https://gitlab.com/techsupportHF/HF_Lung_V1) | **Candidate: yes, with attribution; review before shipping weights** | Not used | ⚠️ license verified 2026-12-17 |
| KAUH chest-wall lung sounds | [CC BY 4.0](https://data.mendeley.com/datasets/jwyy9np4gv/3) | **Candidate: yes, with attribution; review before shipping weights** | Not used | ⚠️ license verified 2026-12-17 |
| RespiratoryDatabase@TR | [CC BY 4.0](https://data.mendeley.com/datasets/p9z4h98s6j/1) | **Candidate: yes, with attribution; review before shipping weights** | Not used | ⚠️ license verified 2026-12-17 |
| ICBHI 2017 | Unverified — official page says freely available for research; mirror CC0 is not authoritative | **Assume no until reviewed** | Not used | ⛔ not cleared |
| MSCAD | [CC BY-NC-SA 4.0](https://zenodo.org/records/7857970), restricted access | **No under public terms; separate license/partnership required** | Not used | ⛔ not cleared |
| HSDreport | No public download/license found | **Assume no until reviewed** | Not used | ⛔ not cleared |
| CaReSound | Hugging Face metadata says Apache-2.0 for QA CSVs; upstream audio licenses govern recordings | **Assume no until upstream rights are resolved** | Not used | ⛔ not cleared |
| ZCHSound | Primary access/license terms unverified | **Assume no until reviewed** | Not used | ⛔ not cleared |
| BMD-HS | Unverified | **Assume no until reviewed** | Not used | ⛔ not cleared |

## Attribution implementation (HLS-CMDS, CC BY 4.0)

Attribution is surfaced in the product and the report payload:

- App footer: `webapp/templates/base.html` (every page).
- Report credits: `webapp/templates/report.html` from `report.credits`.
- Report/API JSON: `credits` field built in `webapp/app/report.py` from
  `config.DATASET_CREDIT`.

Citation text:

> Torabi, Y., Shirani, S., & Reilly, J. P. (2025). *HLS-CMDS: Heart and Lung
> Sounds Dataset Recorded from a Clinical Manikin using Digital Stethoscope.*
> IEEE Data Descriptions. DOI 10.1109/IEEEDATA.2025.3566012. Licensed CC BY 4.0.

## Restricted-data handling

PhysioNet's MIMIC-family DUAs prohibit third-party LLM/API processing. Do **not**
route restricted data through cloud LLMs; the offline `LLMSynthesizer` and a
local Ollama endpoint keep processing on-device.

## Review log

| Date | Reviewer | Change |
|---|---|---|
| 2026-10-06 | Implementation (plan task 1) | Initial registry; HLS-CMDS cleared for commercial use with attribution; ICBHI/BMD-HS flagged unverified. |
| 2026-12-17 | Devin evidence scan | Added SPRSound, HF_Lung_V1, KAUH, RespiratoryDatabase@TR, MSCAD, HSDreport, CaReSound, and ZCHSound after source verification; CC BY resources marked attribution candidates pending shipping-weight review; restricted/unverified resources blocked. |
