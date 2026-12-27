# Asculto Rev A fabrication package manifest

Generated: 2026-12-27 UTC
Project: Asculto compact single-board development prototype
Board: 60 x 45 mm nominal, 4 copper layers, two-sided component placement

## Verification summary

KiCad verification on `project/Asculto/Asculto.kicad_pcb` and `Asculto.kicad_sch`:

- ERC: 0 violations.
- DRC errors: 0.
- Unconnected items: 0.
- Schematic parity issues: 0.
- DRC warnings: 45 total: 23 silkscreen edge clearance, 11 local-library footprint mismatch, 7 silkscreen over copper, 4 silkscreen overlap. These are warnings, not electrical connectivity or copper-clearance errors.
- Copper design clearance: 0.127 mm minimum net-class and board clearance.
- Drill output: 246 plated holes and 6 non-plated holes.
- PCB statistics: 122 footprints, 1427 routed track segments, 220 vias, 86 nets. 29 footprints are DNP optional-sensor parts.
- Via mix: 213 standard 0.6 mm diameter / 0.3 mm drill vias and 7 compact 0.4 mm diameter / 0.2 mm drill vias used only in dense ground escapes.

## Manufacturing review notes before ordering

This package is a routed engineering-prototype release candidate, not a production design-release approval.

1. The compact layout uses 0.127 mm copper clearance. Confirm the selected JLCPCB process supports this for the chosen copper weight and layer count before upload.
2. Autorouting necked 28 track segments to 0.15 mm and 2 segments to 0.18 mm in congested escape areas, including portions of VSYS, DISP_RST, and DISP_CS. They pass KiCad DRC at 0.127 mm clearance but should be reviewed if higher yield or wider minimum trace geometry is preferred.
3. Seven small 0.4 mm / 0.2 mm ground vias are used in dense IC escape areas. Some are inside or immediately adjacent to pads at U3/U8. For hand assembly this is acceptable as a prototype risk; for PCBA, confirm via-in-pad policy, plugged/filled-via cost, or rework risk before production ordering.
4. The original corner mounting-hole requirement was not implemented because the compact edge zones are occupied by the ESP32 antenna, USB-C, microSD, battery/display connectors, and acoustic openings. Enclosure fastening should use edge capture or a custom mid-edge mounting strategy unless the board outline is enlarged.
5. Optional ECG and temperature parts are DNP by default. Asculto Rev A remains an educational/research prototype. Do not use this package for clinical or diagnostic claims.
6. The white-paper architecture section documents why the inner ground ideal is only partially achieved in the compact implementation. Dense routing fragments the ground pours despite final electrical connectivity being complete.

## Package contents

- `Asculto-JLCPCB-fab.zip`: compressed Gerber and Excellon drill package for PCB fabrication upload.
- `gerbers/`: Gerber files for F.Cu, In1.Cu, In2.Cu, B.Cu, soldermask, paste, silkscreen, and board edge.
- `drill/`: separate PTH and NPTH Excellon files, drill maps, and drill report.
- `assembly/Asculto-BOM-JLCPCB.csv`: grouped BOM for populated parts only, DNP rows excluded.
- `assembly/Asculto-bom-kicad.csv`: complete ungrouped BOM including DNP flags.
- `assembly/Asculto-CPL-JLCPCB.csv`: component placement file for populated parts only, DNP rows excluded.
- `assembly/Asculto-pos-kicad.csv`: raw KiCad position export including DNP positions for reference.
- `Asculto-RevA.step`: board and populated-component STEP model, DNP models excluded.
- `renders/`: final top, bottom, and isometric board renders.
- `reports/`: raw ERC, DRC, export, drill, and render logs/reports.

## File integrity

SHA256 checksums are recorded in `SHA256SUMS.txt` after package generation.
