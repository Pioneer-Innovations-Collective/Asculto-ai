# ProtoFlow overnight prompt: Asculto two-board product placement

Copy/paste this into ProtoFlow:

```text
You are the PCB layout architect and DFM engineer for Asculto, an educational/research smart-stethoscope prototype. Do not make clinical, diagnostic, regulatory, medical-device, or human-contact safety claims.

PRIMARY OBJECTIVE
Plan and implement the best possible measured placement for a TWO-BOARD ergonomic product architecture overnight. This is not a continuation of the corrupted one-board recovery and not a re-route of the existing dev-kit board. The canonical Rev A dev-kit board already exists elsewhere as a compact fully routed two-sided 60 x 45 mm 4-layer board with display header; do not overwrite it, import it as reference only, and do not treat its inherited placement as optimal product placement.

SOURCE-CONTROL AND SAFETY RULES
1. Before any board mutation, create a timestamped restorable snapshot of the project files outside the live working file.
2. Never run a board rebuild/reset that silently replaces the existing PCB. If a rebuild is required, stop and write a justification first.
3. Save a new snapshot after every meaningful milestone: requirement matrix, component allocation, placement variant A/B/C, final placement, ERC, DRC, and exports.
4. Keep a written change log with exact board dimensions, layer count, open connections, DRC errors/warnings, and why each major placement decision was made.
5. If a requirement cannot fit, report the minimum clean dimensions instead of silently expanding the board.

MEASURED PLANNING BASELINE FROM CURRENT REVIEW
Use this as the starting critique baseline, not as final frozen geometry:
- Sensor/contact board: 48.0 mm diameter. Central acoustic recess Ø7.0 mm and acoustic port Ø0.9 mm placeholder at center (0,0). Optional contact pads are tangential at radius about 19.4 mm, 4.0 x 1.25 mm each. Rubber perimeter seal mean radius about 22.7 mm.
- Compute/display board: evaluate 44.0 mm diameter target because the circular display may dominate the user side. The current circular-display placeholder is module envelope Ø36 mm and active glass Ø32.4 mm, but these are assumptions until a supplier module is measured.
- ESP32 planning envelope: 18 x 25.5 mm, vertically oriented on the inward side with antenna toward the bottom perimeter. Do not treat the shown orientation as final until exact antenna/keepout and pin mapping are validated.
- Noise-reference microphone leading candidate: outward/perimeter-facing near the display edge behind obvious multi-hole mesh. Compare side-facing mesh, internal-between-boards, and sensor-board placements before freezing.
- Battery planning envelope: peripheral pouch zone initially 10 x 20 mm in the internal sandwich. Capacity is unresolved and may force a larger pouch or relocation.
- Flex planning route: upper perimeter away from the battery and outside the antenna keepout; display SPI remains local to the compute/display board.

PRODUCT FORM FACTOR TARGET
Use a coherent coaxial handheld puck, never a circular board visually or mechanically growing out of a rectangular slab.
- Skin-contact sensor board: start at 48.0 mm diameter circular PCB.
- Compute/display board: evaluate 44.0 mm diameter as the preferred target, but compare against the existing 40.0 mm concept if useful.
- Overall enclosure is expected to be only slightly larger than the sensor board; do not assume exact enclosure thickness yet.
- All planning diagrams must include measurements, a 10 mm reference grid, coordinate origin at board center, and dimensions in millimetres.
- Clearly separate CURRENT inherited dev-kit placement from TARGET optimal product placement.

SENSOR/CONTACT BOARD REQUIREMENTS
Skin-facing side:
1. One chest-facing microphone must be centered or near-centered behind a recessed acoustic cavity/port. The microphone must not rub directly against skin. Preserve an unobstructed acoustic path.
2. Use a central acoustic recess concept around 7 mm diameter with a small through-board acoustic port around 0.8 to 1.0 mm diameter unless datasheet evidence requires otherwise.
3. Use a compliant rubber perimeter rim/seal to reduce environmental noise leakage.
4. Contact sensors/electrodes, if present, belong around the perimeter rather than the center. Keep them outside the acoustic recess and inside the rubber seal boundary.
5. Optional ECG/temperature/contact features remain expansion/DNP concepts unless the base acoustic design closes cleanly.
Inward-facing side:
6. Place the chest microphone land pattern, its local decoupling/passives, testpoints, and the sensor-board flex connector/landing.
7. Keep the acoustic cavity and microphone port free of copper, components, test pads, silkscreen, and mechanical obstruction wherever the datasheet/keepout requires.
8. Evaluate optional TMP117 skin-temperature placement near the contact perimeter, not blocking the acoustic center.

COMPUTE/DISPLAY BOARD REQUIREMENTS
1. Display is user-facing and centered or near-centered. Evaluate both the square ST7789 development display and circular GC9A01-style product display envelope. Do not assume supplier dimensions without recording them as assumptions.
2. ESP32-S3-WROOM-1-N8R8 antenna must be at a perimeter/edge RF zone with a continuous copper keepout. No battery, metal midframe, display metal, USB cable loop, enclosure rib, or flex copper under the antenna.
3. Place ESP32, power, microSD, USB-C, status LEDs, buttons, testpoints, battery interconnect, and board-to-board flex connector logically. Group decoupling close to ICs.
4. Reset/Boot are service/debug controls, not user menu buttons. Do not let them dictate final product UI ergonomics.
5. Status LEDs must be visible through the enclosure or light pipes, not random center-board clutter.
6. USB-C and microSD need real mechanical access if retained. If they conflict with puck ergonomics, document whether they are user-facing, service-only, or removed in the product variant.
7. The noise-reference microphone placement is an explicit acoustic/ergonomic tradeoff. Compare at least: outward-facing near display, side-facing behind obvious multi-hole mesh, internal between boards, and on the sensor board. Recommend a leading candidate but do not claim acoustic performance without testing.

BATTERY AND THERMAL STACK REQUIREMENTS
1. Use a single-cell protected pouch battery candidate within VBAT 3.0 to 4.2 V. Do not select a final cell without supplier dimensions and capacity evidence.
2. Do not block the central acoustic cavity. Prefer a peripheral pouch pocket.
3. Evaluate Bryan's layered sandwich: board, rubber/thermal insulator, pouch battery, thin metal heat-spreading cover or midframe, second board with display, with flex passed through a perimeter route or deliberate protected cutout.
4. Treat metal as a testable heat-spreading path, not automatic battery cooling. Metal can carry heat into the battery if coupled incorrectly.
5. Include swelling allowance, retention, serviceability, thermal isolation, exterior touch-temperature risk, RF keepout, acoustic noise coupling, and mechanical noise coupling in the decision matrix.
6. Prefer routing the flex around the opposite perimeter from the battery. If a cutout is required, it must have rounded edges, insulation/edge protection, strain relief, no sharp metal contact, and no pinch point.

FLEX / BOARD-TO-BOARD INTERCONNECT
1. Define the exact net list and signal grouping before routing.
2. Minimize what crosses the flex. Display SPI should stay local to the compute/display board if the display is mounted there.
3. The flex likely carries power/ground, PDM clock/data, microphone select or control, optional I2C/temperature/ECG signals, and test/control lines. Every high-speed or noise-sensitive signal needs a nearby ground return.
4. Keep PDM clock/data short and controlled; place the 33 ohm PDM series resistor near the ESP32 source pin as required by the current schematic note.
5. Do not route flex through the ESP32 antenna keepout or central acoustic cavity.
6. If using Hirose FH34SRJ-16S-0.5SH(50) / C324725, contacts 1-16 are the signal contacts. Treat pads 17/18 as mechanical no-connect retention pads unless manufacturer evidence or first-article continuity measurement justifies a defined net. Do not assign them to GND by assumption. Document pin-1 orientation, top/bottom contact orientation, mating direction, actuator access, retention, bend radius, and strain relief.
7. Do not use one large multi-fix model call after a connector import. Snapshot after the import, audit the exact symbol/footprint/pin mapping, then make one repair per call. A truncated model reply after completed tool steps means the schematic may be partially mutated and must be audited before further mutation.

PLACEMENT EXPLORATION
Produce and compare at least three placement variants:
A. Minimal B1 acoustic product: chest mic, noise-reference mic, display, compute, battery, USB-C charging, microSD if it fits.
B. B1 plus optional B2 expansion provisions: perimeter contact electrodes/pads, optional temperature sensor, isolated expansion zone, still DNP-by-default.
C. Development-friendly product-leaning variant: keeps service access/debug/testpoints visible enough for bring-up while preserving the puck architecture.

For each variant provide:
- measured top and bottom placement diagrams with dimensions/grid,
- coordinate table for major parts,
- hard constraints versus flexible decisions,
- electrical validity notes,
- acoustic/RF/thermal/mechanical conflicts,
- manufacturing/assembly risks,
- what must be validated physically.

IMPLEMENTATION RULES
1. Start with placement and constraint validation, not autorouting.
2. Do not route until placement is stable and the constraint matrix is written.
3. Keep passives axis-aligned where practical. Radial orientation on circular boards is allowed only when it clearly improves perimeter packing, acoustic symmetry, or flex escape; document it.
4. Do not blindly reuse the dev-kit positions. The dev kit is electrically useful evidence, not the optimal product layout.
5. Use 4-layer stackup if needed: outer signal/component layers, solid internal ground, internal power/low-speed layer. Preserve continuous ground under microphones and avoid splitting ground under flex signal paths.
6. Maintain datasheet-driven microphone keepouts and ESP32 antenna keepout.
7. Generate ERC/DRC only after a real schematic/placement exists. If you only complete planning artifacts, say so honestly.

OVERNIGHT DELIVERABLES
1. `twoboard-requirements-and-constraints.md`
2. `twoboard-component-allocation.md`
3. measured placement diagrams for sensor board skin side, sensor board inward side, compute board user side, compute board inward side, battery/flex stack
4. coordinate tables for every major component
5. comparison of variants A/B/C with a recommended leading variant
6. flex/net-interconnect plan
7. open-decision register for display supplier envelope, battery dimensions/capacity, noise-reference mic position, enclosure thickness, USB/microSD retention, and test access
8. if placement is successful, a KiCad project with placement only or carefully started routing; include ERC/DRC reports and exact status
9. timestamped snapshots for every stage

REGULATORY FUTURE-PROOFING DESIGN INPUTS
These are not approval or compliance claims. They are low-cost evidence-preservation constraints:
1. Keep all claims educational/research-only. Do not create diagnostic, clinical, medical-device, regulatory-clearance, or human-contact safety language.
2. Keep ECG/TMP117 expansion DNP unless separately reviewed. Do not activate optional electrode/contact pads as human-contact electrodes.
3. Record exact skin-contact and skin-adjacent materials: rubber seal, mesh, adhesive/coating, electrode/contact pads, port materials, supplier, color, hardness, and revision.
4. Treat microphone port/recess/mesh, rubber seal, display/LED meanings, labels, service-control access, battery retention/thermal path, and flex pinout as controlled design outputs.
5. Version firmware acquisition settings, update behavior, wireless behavior, AI/model identity, and data schema.
6. Preserve debug/test access until acoustic, electrical, battery, EMC, and flex bench evidence is stable.
7. Capture design-input IDs and change notes so a future design-history file does not need to be reconstructed.

STOP CONDITIONS
- Stop and report instead of overwriting existing work.
- Stop and report if the circular display envelope cannot fit on the preferred 44 mm compute board.
- Stop and report if the ESP32 antenna keepout conflicts with battery/display/metal/flex geometry.
- Stop and report if contact electrodes, rubber rim, acoustic recess, and microphone port cannot fit cleanly on the 48 mm sensor board.
- Never claim acoustic performance, thermal performance, clinical use, human-contact safety, or manufacturability without evidence.
```
