# Asculto FDA future-proofing memo

Date: 2026-12-27  
Status: planning memo for design control preparation. Educational and research prototype only. This is not legal advice, regulatory advice, a regulatory clearance or approval claim, a clinical or diagnostic claim, a safety claim, or authorization for human-contact use.

## 1. Purpose and boundary

Bryan's direction is to future-proof Asculto at low cost. The correct interpretation is not to certify Rev A now. It is to avoid hardware, software, documentation, and materials decisions that would make a later regulatory program unnecessarily expensive or force a redesign.

Current boundary:

- Rev A is an educational/research prototype, not a medical device, not diagnostic, not clinically validated, and not regulatory-cleared.
- The optional ECG/TMP117 expansion remains DNP by default.
- No human-contact ECG experiment is authorized until electrical safety, privacy, consent, governance, and bench validation are reviewed.
- The educational/research evidence pathway and the future clinical pathway must remain separate.

This memo consolidates the existing regulatory posture in `docs/BusinessPlan.md` section 26, the FDA groundwork already planned in the roadmap and ClickUp, the refined hardware specification's Tier C clinical-pathway boundary, and current FDA public classification/guidance facts.

## 2. Verified FDA reference points

These are reference points for planning only. They do not establish Asculto's final classification, predicate, product code, or pathway.

| Reference | Verified planning fact | Asculto implication |
|---|---|---|
| FDA product code DQD | Electronic stethoscope, 21 CFR 870.1875, Class II, 510(k), GMP exempt = No | Most direct reference point for a future regulated electronic-stethoscope configuration if intended use and claims match |
| FDA product code DQC | Phonocardiograph, 21 CFR 870.2390, Class I, 510(k)-exempt but not GMP exempt | Possible function-specific reference for phonocardiograph behavior, but exemption does not remove quality-system obligations |
| FDA product code DPS | Electrocardiograph, 21 CFR 870.2340, Class II, 510(k) | Relevant only if ECG is activated as a regulated function; not a reason to populate the DNP expansion now |
| FDA K213794 example | Eko Murmur Analysis Software used DQD/DQC/DPS codes and clinician decision-support indications, not sole diagnosis | Example of how claims affect pathway and evidence; not an Asculto predicate or equivalence claim |
| FDA design controls | Class II/III manufacturers must follow 21 CFR 820.30 design controls | Start low-cost design-history habits now instead of reconstructing evidence later |
| FDA software guidance | Premarket software documentation is expected for device software functions | Firmware, app behavior, AI analysis, and update behavior must be controlled if they later become device functions |
| FDA cybersecurity guidance | Applies to devices containing software, firmware, programmable logic, or device software functions | Connectivity, update, and data paths should not be added casually if future regulation is desired |
| FDA EMC guidance | Electrically powered devices or devices with electronic functions need EMC evidence appropriate to use environment and risk | Keep grounding, ESD, RF, display, microphone, and cable decisions reviewable rather than hidden |
| FDA human factors guidance | User interface includes display, controls, packaging, labels, and instructions | Display, LEDs, service buttons, connector access, labeling, and instructions are design inputs, not decoration |
| FDA ISO 10993-1 guidance | Direct or indirect body-contact devices are evaluated as whole devices for adverse biological response | Rubber seal, skin-adjacent materials, optional electrodes, adhesives, coatings, and port/mesh materials need controlled records |

Primary source links are listed in section 9.

## 3. Low-cost design-control habits to start now

These habits are inexpensive during prototype development and expensive to reconstruct later.

| Habit | Minimum implementation now | Cost avoided later |
|---|---|---|
| Requirements with IDs | Write measurable acoustic, electrical, mechanical, software, labeling, and DNP-boundary requirements | Ambiguous redesign and untraceable verification |
| Design-history index | Keep one controlled index of requirements, drawings, BOM, firmware versions, test records, reviews, and changes | Manual reconstruction of the design history file |
| Claims/features matrix | Mark every feature as educational/research, DNP, development-only, or future clinical-pathway candidate | Accidental diagnostic claims or uncontrolled feature creep |
| Change-control log | Record changes to PCB, enclosure, firmware, materials, suppliers, labels, and test methods | Repeated testing after untracked changes |
| Verification traceability | Link requirement ID to test method, evidence file, reviewer, and result | Duplicate tests and missing proof during Pre-Sub or submission preparation |
| Supplier/material records | Preserve exact part numbers, materials, colors, coatings, adhesives, and suppliers | Biocompatibility and manufacturing-gap reassessment |
| Software/firmware versioning | Version firmware, acquisition parameters, AI/model identity, update method, and data schema | Unclear software validation boundary |
| Bench evidence capture | Save raw test files, photos, calibration state, board revision, firmware hash, and test setup | Unusable informal prototype measurements |

This does not mean Rev A is operating under a certified quality-management system. It means the project is preserving the raw material needed for a future design-control program.

## 4. Hardware implications for the two-board puck

| Design element | Future-proofing rule | Reason |
|---|---|---|
| Board partition | Keep the 48 mm circular skin/contact-side board and 44 mm compute/display-board candidate as separately documented subassemblies | Enables controlled interface, independent test evidence, and clearer design-transfer documentation |
| Chest microphone recess/port | Freeze and document port diameter, depth, mesh, acoustic seal, cleaning/ingress path, adjacent materials, and revision | Acoustic geometry affects performance, cleaning, materials, and human-factors evidence |
| Rubber perimeter seal | Record exact material, supplier, hardness, color, adhesive, surface treatment, and skin-contact exposure | A late material substitution can force biocompatibility and acoustic reassessment |
| Optional perimeter contact/electrode pads | Keep DNP/unvalidated by default; do not activate as human-contact electrodes without safety, governance, privacy, consent, and bench review | Prevents accidental migration from acoustic prototype to patient-contact ECG configuration |
| Noise-reference microphone | Document whether it is outward/perimeter-facing, side-mesh, internal, or sensor-board mounted; record mesh geometry and acoustic isolation | Noise-cancellation claims and acoustic validation depend on exact placement and enclosure path |
| Display, LEDs, service controls | Treat display glass, status lights, labels, instructions, and service-control access as user-interface design inputs | Human-factors evidence includes more than electrical correctness |
| Battery pouch and thermal sandwich | Record cell supplier, protection, connector keying, retention, swelling allowance, thermal path, assembly order, and replacement posture | Battery and enclosure decisions affect safety review, reliability, serviceability, and manufacturing cost |
| Flex interconnect | Control pinout, contact numbering, pin-1 orientation, mating orientation, retention, strain relief, bend radius, assembly sequence, and continuity tests | Flex interface errors are expensive after enclosure or tooling freeze |
| FH34SRJ shell/retention pads 17/18 | Treat as mechanical no-connects unless manufacturer evidence or first-article measurement justifies a defined net | Hirose documentation reviewed in the current planning thread does not define them as signal contacts or state a common-net relationship |
| Debug/test access | Preserve testpoints, firmware programming access, rail measurement access, microphone-path test access, and controlled service documentation | Removing access too early makes later verification expensive |

## 5. Verification and evidence matrix

| Area | Evidence to start capturing now | Future regulatory relevance |
|---|---|---|
| Classification and claims | Intended-use statement, claims matrix, DQD/DQC/DPS mapping, DNP list, future predicate review | Determines whether 510(k), exemption, De Novo, or another pathway is even relevant |
| Design controls | Requirements, design inputs/outputs, reviews, change log, risk analysis, verification trace, design-history index | 21 CFR 820.30 design-control reconstruction cost |
| Acoustic performance | Microphone sensitivity, noise floor, frequency response, clipping, chest/reference isolation, port/mesh comparison, placement repeatability | Supports stethoscope/phonocardiograph performance evidence; exact acceptance criteria remain unresolved |
| Electrical/EMC | Grounding strategy, ESD layout, USB/charging behavior, radio/display/microphone interference, pre-scan observations | FDA EMC guidance and later formal test planning |
| Software | Firmware version, acquisition settings, signal-quality behavior, software requirements, test results, update path, AI/model identity | FDA device-software premarket documentation if the software becomes a device function |
| Cybersecurity | Data interfaces, pairing/update model, threat notes, authentication/authorization decisions, logging posture | FDA cybersecurity premarket/QMS guidance |
| Human factors | Placement instructions, display/LED meaning, grip/occlusion observations, connector/service access, labeling drafts | FDA human-factors and usability-engineering guidance |
| Biocompatibility/materials | Skin-contact material inventory, adhesives/coatings, seal material, electrodes if any, cleaning/contact duration assumptions | FDA ISO 10993-1 whole-device assessment planning |
| Battery/mechanical | Cell documentation, protection, retention, swelling clearance, thermal measurements, drop/strain observations | Safety, reliability, manufacturability, and design-transfer cost |
| Flex/interconnect | Pinout, continuity, contact resistance screening, mating cycles, retention/strain relief, bend/fatigue observations | Interface reliability and production verification |

## 6. Cost-saving decisions and expensive traps

Cost-saving decisions:

1. Keep ECG/TMP117 DNP until a governed experiment and future pathway decision exist.
2. Keep skin-contact area small, controlled, and documented.
3. Freeze microphone port, seal, mesh, battery, flex pinout, and connector choices before enclosure tooling.
4. Use the minimum flex signal count and preserve controlled spare lines rather than redesigning the interface repeatedly.
5. Preserve debug/test access in development units even if production units later hide it.
6. Capture bench evidence during prototype work with board revision, firmware hash, setup photos, and raw data.
7. Separate research data from future clinical evidence instead of pretending early data is clinical validation.

Cost-increasing traps:

1. Making diagnostic or clinical claims in public copy, firmware UI, pitch materials, or labeling.
2. Activating optional electrode/contact pads before electrical-safety, governance, privacy, consent, and bench review.
3. Changing skin-contact seal material, adhesive, mesh, or acoustic port late without change control.
4. Treating DQC 510(k)-exempt status as if it also removed GMP or design-control obligations.
5. Assuming K213794 or another cleared product is automatically an Asculto predicate.
6. Adding wireless/cloud/AI behavior without recording whether it is a device software function or accessory function.
7. Removing service access or testpoints before acoustic, EMC, battery, and flex evidence is stable.
8. Assigning connector shell/retention pads to ground or a signal without manufacturer evidence or measured justification.

## 7. Pre-Sub question outline

These are future questions only, not a current submission plan.

1. For the intended use and claims Asculto eventually selects, how should the configuration be classified across DQD, DQC, DPS, or a combination?
2. If a phonocardiograph function is pursued under DQC, what obligations remain given that DQC is 510(k)-exempt but not GMP exempt?
3. If ECG is activated, how should the DPS electrocardiograph function and its FDA-recognized standards be handled?
4. Which software functions would FDA consider device software functions, and what documentation level would be expected?
5. What cybersecurity documentation would be expected for the intended connectivity, update mechanism, and data flow?
6. What EMC evidence would be appropriate for the intended use environment and device architecture?
7. What human-factors evidence would be expected for the display, lights, placement, instructions, packaging, and labels?
8. What biocompatibility evidence would be expected for the rubber seal, skin-adjacent materials, acoustic port/mesh materials, and any optional contact surfaces?
9. What bench evidence should exist before clinical validation or a future 510(k) strategy is funded?
10. Can K213794 or another device serve as a predicate example, and what claim differences would prevent that?

## 8. Immediate placement-plan additions

Add these as controlled design inputs rather than optional documentation:

- FDA-FP-001: Current hardware and software claims shall remain educational/research-only unless changed through explicit product governance.
- FDA-FP-002: Optional ECG/TMP117 hardware shall remain DNP unless activation is separately reviewed.
- FDA-FP-003: Skin-contact and skin-adjacent materials shall have controlled supplier/material records before enclosure freeze.
- FDA-FP-004: Microphone port, recess, mesh, and acoustic-seal geometry shall be version-controlled and treated as performance-critical design outputs.
- FDA-FP-005: The flex pinout, connector orientation, retention method, shell-pad disposition, and strain relief shall be documented before board routing is frozen.
- FDA-FP-006: Battery cell, protection, retention, swelling clearance, thermal path, and replacement/assembly posture shall be documented before enclosure freeze.
- FDA-FP-007: Display, LEDs, service controls, labels, and instructions shall be tracked as user-interface design inputs.
- FDA-FP-008: Firmware acquisition settings, update behavior, wireless behavior, AI/model identity, and data schema shall be versioned.
- FDA-FP-009: Debug/test access shall not be removed before acoustic, electrical, battery, EMC, and flex bench evidence is stable.
- FDA-FP-010: No metal, battery, display metal, or flex copper shall occupy the RF keepout unless RF review and test evidence justify the change.

## 9. Source links

- FDA product classification DQD, electronic stethoscope: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?id=DQD
- FDA product classification DQC, phonocardiograph: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?id=DQC
- FDA product classification DPS, electrocardiograph: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?id=DPS
- FDA K213794 example, Eko Murmur Analysis Software: https://www.accessdata.fda.gov/cdrh_docs/pdf21/K213794.pdf
- FDA design controls and quality-system discussion: https://www.fda.gov/medical-devices/premarket-approval-pma/pma-quality-system
- FDA device software premarket guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/content-premarket-submissions-device-software-functions
- FDA device software functions/mobile applications policy: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/policy-device-software-functions-and-mobile-medical-applications
- FDA cybersecurity guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cybersecurity-medical-devices-quality-management-system-considerations-and-content-premarket
- FDA EMC guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/electromagnetic-compatibility-emc-medical-devices
- FDA human factors guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/applying-human-factors-and-usability-engineering-medical-devices
- FDA ISO 10993-1 biocompatibility guidance: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-international-standard-iso-10993-1-biological-evaluation-medical-devices-part-1-evaluation-and

DeepSeek first-pass drafting cost: $0.007193 total across two reviewed runs. Devin reviewed and edited the output; no unreviewed DeepSeek output is included verbatim.
