# Asculto hardware business and pitch narrative addendum

Date: 2026-12-27
Source: Devin PCB Designer session https://app.devin.ai/sessions/fc47e73703944518aa47a856c1cbc402
Status: Devin-reviewed narrative input for product white paper, business plan, and pitch deck updates. Educational and research prototype only. No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claims.
DeepSeek drafting cost: $0.001847.

# Product White Paper Narrative

## Asculto Rev A: From Electronics Proof to Ergonomic Architecture

Asculto is a smart-health and auscultation research brand under Pioneer Innovations Collective. The program is an educational and research prototype effort only. It is not a clinical, diagnostic, safety, regulatory, or medical-device program, and it does not claim validation, accuracy, suitability for use on people, or human-contact safety.

### What changed

The compact Asculto Rev A development PCB is now real, routed, and packaged for fabrication review. This is the first hardware milestone that moves Asculto from schematic intent to a reviewable electrical development kit.

- One-board Rev A development PCB at 60 x 45 mm nominal, 4 layers, two-sided placement.
- Verification status: 0 ERC violations, 0 DRC errors, 0 unconnected items, 0 schematic-parity issues.
- Fabrication package generated: Gerbers, drill files, BOM, CPL with DNP handling, STEP, renders, manifest, and checksums.
- 122 PCB footprints including DNP and testpoints; 68 active BOM rows after DNP exclusion; 29 DNP optional-sensor parts.
- Core architecture: ESP32-S3-WROOM-1-N8R8, USB-C, BQ24074 charger and power path, MAX17048 gauge, microSD, two PDM microphones, and a display header for ST7789 or GC9A01 panels.
- Optional DNP sheet for ADS1292R and TMP117 remains a design option, not a validated subsystem.
- Display pinout uses IO13 and IO14 as shared SPI clock and data with separate chip select. IO12, IO3, IO45, and IO46 handle control and backlight with boot-safe pulls. IO35 through IO37 are unavailable because in-package octal PSRAM uses them.

### What this means

The compact board is the electrical development kit. It proves that the core compute, power, storage, display interface, and dual-microphone signal path can be captured on one compact board with a complete fabrication package. It does not prove acoustic performance, enclosure fit, manufacturing yield, or product readiness.

The two-board variant is the ergonomics-led concept. It separates the skin-facing sensor and contact board from the outward-facing circular compute and display board inside a coherent handheld puck architecture. The current measured planning baseline is a 48 mm sensor/contact board and a 44 mm compute/display-board candidate, with explicit acoustic, RF, display, battery, flex, service-control, and validation constraints rather than inherited dev-kit positions. Regulatory future-proofing is now a design input: preserve design-control evidence, material/supplier records, software versioning, human-factors inputs, and low-cost test traceability without making any current medical-device or approval claim. Battery integration is now part of that architecture decision: the leading concept is a protected single-cell Li-ion/LiPo pouch in a peripheral inter-board pocket or behind the main/display board, with a testable insulating spacer and metal heat-spreading sandwich rather than an assumed thermal solution. The skin-facing board concept includes a central recessed or ported microphone, perimeter contact sensors or electrodes, and a rubber perimeter acoustic rim. The main board concept includes ESP32-S3, a centered display, USB-C, microSD, power, and an outward-facing noise-reference microphone candidate, connected to the sensor board by a short internal flex interconnect candidate.

### Why the two-board comparison matters

The compact one-board design answers an electronics question: can the system be built and packaged as a development kit? The two-board concept answers a product-architecture question: can the sensing surface and the user-facing compute and display be separated for better ergonomics, acoustic isolation, and enclosure design?

That comparison is now the central hardware decision. It forces the team to resolve four items before committing to a product-like form factor:

- Second noise-reference microphone location: internal cavity, outward-facing near display, or side-facing mesh or multi-hole rim.
- Board-to-board interconnect: short flex ribbon, fine-pitch mezzanine, prototyping header, or soldered wires. A flex ribbon is currently the most product-like candidate.
- Acoustic path and enclosure ergonomics.
- Manufacturing and assembly robustness.
- Battery capacity, placement, thermal path, RF keepout, acoustic noise coupling, and flex routing through a perimeter channel or controlled cutout.

### Caveats as engineering discipline

Rev A is a prototype release candidate, not production approval. The current design has 0.127 mm minimum clearance, 28 necked 0.15 mm track segments, 2 necked 0.18 mm segments, and seven compact 0.4/0.2 mm ground vias in dense escapes. There are 45 DRC warnings, mostly silkscreen and local-library footprint mismatch classes, with no DRC errors. Corner mounting holes are not implemented because the compact perimeter is occupied by antenna, USB-C, microSD, connectors, and acoustic openings. There are also no fiducials, tooling holes, or panelization definition, and active through-hole development connectors remain. Enclosure retention and production-style PCBA process definition remain unresolved.

These caveats are not hidden. They define the next engineering gate. The value of Rev A is that the team can now review a complete fabrication package, identify the exact constraints, and decide whether the next revision should remain a one-board development kit or advance the two-board ergonomic concept.

# Business Plan: Hardware and Commercialization Section

## Current Hardware Position

Asculto has completed a routed, packaged Rev A development PCB. This is a tangible engineering asset and a credible base for investor review, supplier conversations, and the next prototype cycle.

- Compact one-board Rev A is the electrical development kit.
- The fabrication package is generated and reviewable.
- The design includes a configurable DNP optional-sensor sheet, which preserves a path to different research configurations without committing to unvalidated features.
- The two-board ergonomic concept is defined at the architecture level but not yet built or validated.
- Acoustic performance, electrical bring-up, enclosure ergonomics, interconnect, manufacturing yield, and assembly robustness remain unvalidated.

## Commercialization Path

Asculto should advance through evidence-gated hardware stages. The goal is disciplined progress from electronics proof to ergonomic architecture to acoustic evidence, not inflated clinical claims.

- Stage 1: Rev A fabrication and bring-up. Confirm power, compute, storage, display interface, and microphone capture in a lab setting.
- Stage 2: Acoustic bench characterization. Document microphone behavior, noise-reference placement, and enclosure effects in a research context.
- Stage 3: Two-board ergonomic prototype. Build and compare interconnect options, with flex ribbon as the leading candidate.
- Stage 4: Enclosure and assembly iteration. Resolve retention, acoustic openings, and serviceability.
- Stage 5: Later hardware revisions and compliance work before any reward pre-order campaign.

## Funding and Use of Funds

The data room funding mix is $400k pre-seed SAFE plus NIH SBIR Phase I plus possible Kickstarter or Indiegogo reward pre-orders after later hardware revisions and compliance work.

Primary use of funds:

- Rev A fabrication, assembly, and electrical bring-up.
- Acoustic test fixtures and bench characterization.
- Two-board ergonomic prototype and interconnect evaluation.
- Enclosure design and assembly robustness testing.
- Documentation, configuration control, and supplier readiness.

## Commercial Risks and Controls

- Technical risk: compact layout constraints and unresolved enclosure retention. Control: stage-gated revisions and explicit design reviews.
- Acoustic risk: microphone placement and noise-reference location are unresolved. Control: bench characterization before product-form commitment.
- Manufacturing risk: fine features, dense placement, necked segments, missing panelization/fiducial strategy, and mixed through-hole development connectors may affect yield or assembly cost. Control: fabrication review, assembler DFM review, panel/process definition, design-rule cleanup, and pilot assembly feedback.
- Commercial risk: premature product claims. Control: research-prototype language, no clinical or diagnostic claims, and no pre-order campaign before later hardware revisions and compliance work.
- Execution risk: architecture drift between one-board and two-board paths. Control: use the comparison as a formal decision gate with documented criteria.

# Pitch Deck Slide Narrative

## Slide 1: Asculto Hardware: From Electronics Proof to Ergonomic Architecture

Speaker notes: Asculto is a research hardware program under Pioneer Innovations Collective. We are showing disciplined progress, not clinical claims. The key update is that the compact Rev A board is routed and packaged, and we now have a real architecture decision between a one-board development kit and a two-board ergonomic concept.

## Slide 2: What Changed: Rev A Is Real and Packaged

Speaker notes: The compact one-board Rev A PCB is fully routed at 60 x 45 mm nominal, 4 layers, two-sided placement. Verification shows 0 ERC violations, 0 DRC errors, 0 unconnected items, and 0 schematic-parity issues. The fabrication package includes Gerbers, drill files, BOM, CPL with DNP handling, STEP, renders, manifest, and checksums. This is a reviewable engineering asset.

## Slide 3: Engineering Evidence, Not Claims

Speaker notes: The design has 122 PCB footprints including DNP and testpoints, 68 active BOM rows after DNP exclusion, and 29 DNP optional-sensor parts. Core components include ESP32-S3, USB-C, BQ24074 charger and power path, MAX17048 gauge, microSD, two PDM microphones, and a display header. The optional ADS1292R and TMP117 sheet remains a design option, not a validated subsystem.

## Slide 4: Two Architectures, One Decision

Speaker notes: The compact one-board design is the electrical development kit. The two-board variant is the ergonomics-led concept: a circular skin-facing sensor and contact board plus a circular outward-facing compute and display board in a coaxial puck stack. The skin-facing concept includes a central recessed or ported microphone, perimeter contact sensors or electrodes, and a rubber perimeter acoustic rim. The main board carries compute, display, USB-C, microSD, power, and a noise-reference microphone candidate.

## Slide 5: Why the Two-Board Comparison Matters

Speaker notes: The one-board design answers whether the electronics can be built and packaged as a development kit. The two-board concept answers whether sensing and user-facing compute should be separated for ergonomics, acoustic isolation, and enclosure design. The unresolved items are the second noise-reference microphone location, the board-to-board interconnect, acoustic performance, enclosure retention, and battery/thermal integration. A flex ribbon is currently the most product-like interconnect candidate. The preferred battery direction is a protected single-cell pouch, but its size, metal heat-spreading coupling, and placement must be validated before freezing the puck outline.

## Slide 6: Battery and Thermal Architecture Are Product Decisions

Speaker notes: The two-board design creates a natural sandwich volume, but that does not automatically solve thermals. The leading electrical direction is a protected single-cell Li-ion or LiPo pouch matched to the existing 3.0 to 4.2 V system. The industrial-design direction is an insulating spacer plus thin metal heat-spreading cover or midframe, with the flex routed through a perimeter channel or protected cutout. The metal can help only if it moves heat away from the battery and skin-facing surfaces; otherwise it can carry compute heat into the battery. Battery capacity, exterior temperature, RF behavior, acoustic noise, and assembly must be validated before freezing the enclosure.

## Slide 7: Honest Caveats Signal Discipline

Speaker notes: Rev A is a prototype release candidate, not production approval. It has 0.127 mm minimum clearance, necked track segments, compact ground vias, dense passive placement, no fiducials, no tooling or mounting holes, no panelization definition, and active through-hole development connectors. There are 45 DRC warnings, mostly silkscreen and local-library footprint mismatch classes, with no DRC errors. Enclosure retention and production-style PCBA process definition are unresolved. These are known constraints, not surprises.

## Slide 8: Commercialization Path: Staged and Evidence-Gated

Speaker notes: We will fabricate and bring up Rev A, run acoustic bench characterization, build a two-board ergonomic prototype, iterate the enclosure, and only then consider later hardware revisions and compliance work. Reward pre-orders are a possible later step after hardware revisions and compliance work, not a current commitment. The funding mix is $400k pre-seed SAFE plus NIH SBIR Phase I plus possible later reward pre-orders.

## Slide 9: Use of Funds and Next Milestones

Speaker notes: Funds go to Rev A fabrication and assembly, electrical bring-up, acoustic test fixtures, the two-board prototype, battery/thermal mock-ups, interconnect evaluation, enclosure design, and documentation. The next milestones are Rev A bring-up, acoustic bench data, a two-board prototype decision, battery capacity and thermal validation, and a documented enclosure and retention plan. The story is disciplined progress from electronics proof to ergonomic architecture to acoustic evidence.
