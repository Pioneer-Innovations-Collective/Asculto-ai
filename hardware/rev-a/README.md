# Asculto Rev A hardware prototype release candidate

Date: 2026-12-27
Status: engineering prototype release candidate, not production approval. Educational and research prototype only. No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claims.

## Contents

- `kicad/`: canonical compact 60 x 45 mm nominal 4-layer KiCad project and local symbol/footprint/3D libraries.
- `fabrication/`: complete JLCPCB fabrication package, assembly BOM/CPL, verification reports, renders, and manufacturing manifest.
- `docs/`: technical audit white paper, business and pitch narrative addendum, revised conceptual two-board ergonomic puck OBJ massing model, reproducible concept-render scripts, comparison renders, battery/thermal architecture analysis, placement orientation/DFM audit, and measured two-board placement plan.

## Verification result

Canonical project: `kicad/Asculto.kicad_pcb` and `kicad/Asculto.kicad_sch`.

- ERC: 0 violations
- DRC errors: 0
- Unconnected items: 0
- Schematic parity issues: 0
- DRC warnings: 45 total, mostly silkscreen edge clearance, silkscreen over copper, silkscreen overlap, and local-library footprint mismatch classes
- Drill output: 246 plated holes and 6 non-plated holes
- PCB statistics: 122 footprints, 1427 routed track segments, 220 vias, 86 nets
- DNP optional sensor parts: 29 footprints

## Manufacturing caveats before ordering

The compact layout closes electrically but uses aggressive geometry. Review these items with the selected fabrication and assembly process before ordering:

1. 0.127 mm minimum copper clearance.
2. 28 track segments necked to 0.15 mm and 2 segments necked to 0.18 mm in congested escapes.
3. Seven compact 0.4 mm diameter / 0.2 mm drill ground vias in dense escapes, some inside or adjacent to U3/U8 pads.
4. No corner mounting holes. Enclosure retention must use edge capture, adhesive, flex features, or a revised outline.
5. Optional ECG and temperature parts are DNP by default.
6. No fiducials, tooling/mounting holes, or panelization/tooling-strip definition are present. Production-style PCBA needs an assembler-specific panel and process strategy.
7. Active assembly is intentionally single-sided, but mixed SMT plus through-hole development connectors remain. J3, J4, and J6 are active through-hole development connectors.

See `fabrication/MANIFEST.md` for the full manufacturing note set and file inventory.

## Architecture documentation

The compact one-board design is the electrical development kit. The revised two-board concept in `docs/` is an ergonomic puck massing model, not fabrication geometry. It exists to compare a coaxial circular skin-contact sensor board, circular compute/display board, internal flex interconnect, enclosure massing rings, and a peripheral battery/thermal sandwich against the one-board development PCB before either product direction is industrialized. See `docs/asculto-battery-thermal-architecture.md` for the battery chemistry, placement, metal heat-spreading sandwich, flex-cutout, RF, acoustic-noise, and validation-gate analysis. See `docs/asculto-placement-dfm-audit.md` for the passive-rotation, spacing, fiducial, panelization, mixed-assembly, and dev-kit versus production audit. See `docs/asculto-twoboard-placement-plan.md` for the measured two-board target placement plan, coordinate tables, flex/net strategy, variant comparison, and validation gates. See `docs/asculto-fda-futureproofing.md` for the low-cost regulatory design-input and evidence-preservation memo.
