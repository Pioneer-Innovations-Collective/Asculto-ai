# Asculto two-board target placement plan

Date: 2026-12-27
Status: measured concept-placement plan, not fabrication geometry, not routed PCB evidence, and not production approval. Educational and research prototype only. No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claims.
DeepSeek first-pass drafting attempts cost: $0.007496 total across two runs. Devin reviewed the usable second-pass output and used it as input; no unreviewed DeepSeek output is included verbatim.

![Measured two-board target placement plan](renders/asculto-twoboard-placement-plan.png)

![Battery, thermal, and flex stack planning section](renders/asculto-twoboard-stack-plan.png)

## 1. Purpose and interpretation

This plan converts the two-board puck concept into a measured placement target that can be critiqued before schematic or PCB implementation. It deliberately does **not** copy the compact Rev A dev-kit placement. The dev-kit board is useful electrical evidence, but its layout is inherited, dense, connector-heavy, and shaped by one-board routing constraints.

The diagrams use a coordinate origin at board center, millimetre units, a 10 mm reference grid, and exact target board diameters. Rectangles and circles are planning envelopes, not final physical package outlines or final mechanical CAD. Dashed items are optional, assumed, supplier-dependent, or unresolved.

## 2. Placement verdict

The leading placement concept is feasible as a planning architecture, but only with unresolved supplier envelopes and validation gates:

- Skin/contact board target: **48.0 mm diameter**.
- Compute/display board target: **44.0 mm diameter**, increased from the earlier 40 mm concept because a circular product display may consume most of the board surface.
- Display assumption used in the diagram: circular module envelope **Ø36 mm** with active glass **Ø32.4 mm**. This is a placeholder, not a supplier measurement. A square ST7789 development display can use a smaller envelope, but it is not automatically the final product display.
- Sensor-board skin side is dominated by the acoustic recess, perimeter seal, and optional contact pads. It should remain visually and mechanically simple.
- Compute/display board user side is display-dominated. Almost everything else belongs on the inward side or in perimeter apertures/light pipes.
- The noise-reference microphone leading candidate is an outward/perimeter-facing aperture near the display edge behind obvious multi-hole mesh. This is a hypothesis, not validated acoustic design.
- Battery remains a peripheral pouch pocket in the internal sandwich, initially **10 x 20 mm** as a planning envelope. Capacity is unresolved and may force a larger pouch, thicker puck, or relocation behind the display.
- The flex should run along the perimeter away from the battery and outside the antenna keepout. A cutout is a fallback, not the preferred route.

## 3. Recommended component allocation

| Function | Board and side | Placement intent | Reason |
|---|---|---|---|
| Chest microphone MIC1 | Sensor board, inward-facing side, centered behind acoustic port | Center at (0,0) behind the through-board acoustic path | Shortest controlled acoustic path; avoids skin abrasion while coupling chest sound |
| MIC1 decoupling/passives | Sensor board, inward-facing side | Immediately adjacent to MIC1 | Local supply filtering and short returns |
| Optional contact electrodes/pads | Sensor board, skin-facing perimeter | Radius about 19.4 mm, tangential pads | Contact access without occupying central acoustic zone |
| Optional TMP117 or thermal contact target | Sensor board, perimeter away from center | Around radius 13.5 mm in the planning diagram | Skin-proximate temperature sensing without blocking acoustics; optional/DNP |
| Optional ECG/ADS1292R front-end zone | Sensor board, inward side, lower-left expansion zone | DNP expansion zone only in baseline | Keeps electrode front-end near contacts if later populated; not part of default acoustic product |
| Sensor flex landing | Sensor board, inward side, upper perimeter | Center around (0,18.0), 12 x 4 mm planning envelope | Short perimeter interconnect path away from central acoustic channel |
| Display | Compute/display board, user-facing center | Center around (0,1.0), display-dominated | User-facing product interface |
| ESP32-S3 module | Compute/display board, inward side, lower half | Center around (0,-4.5), antenna toward bottom perimeter | Preserves antenna perimeter/keepout while allowing display opposite side |
| ESP32 antenna/RF keepout | Compute/display board bottom perimeter | Planning sector around bottom arc, no battery/metal/flex/display copper | RF preservation is a hard constraint |
| R40 PDM series resistor | Compute/display board inward side beside correct ESP32 IO4 pin | Diagram position is only a placeholder until exact module pin orientation is mapped | Must be within 3 mm of the ESP32 source pin |
| MIC2 noise-reference microphone | Compute/display board right perimeter, coupled to outward aperture/mesh | Center around (17,-2.5) in planning coordinates | Leading candidate for environmental-noise reference without chest-skin contact |
| USB-C and ESD | Compute/display board left perimeter | Edge access; ESD immediately adjacent | Cable insertion and ESD current path are hard constraints |
| microSD | Compute/display board upper-right perimeter | Service or user slot decision unresolved | Card insertion/removal clearance is mechanical, not just electrical |
| Power/charger/regulators/gauge | Compute/display board inward upper half | Clustered by power flow, decoupling close to each IC | Short power loops and controlled thermal review |
| Battery interface | Compute/display board inward right side near pouch zone | Close to gauge/charger power path | Short battery power connections |
| Status LEDs | Compute/display board upper rim or light pipes | Visible but outside display active area | Purposeful status indication, not center-board clutter |
| Reset/Boot | Compute/display board service-accessible edge or hidden service zone | Not user menu buttons | Development/service function only |
| Test access | Both boards, inward/service positions | Pogo/test pad groups rather than large product headers | Production test and bring-up without dev-kit header bulk |

## 4. Measured target coordinates

Planning coordinates in millimetres, origin at each board center. These are critique coordinates, not final placement output.

### Sensor/contact board, 48 mm diameter

| Item | Side | Center or geometry | Envelope used in diagram | Status |
|---|---|---:|---:|---|
| Acoustic recess | Skin | (0,0) | Ø7.0 mm | Target concept |
| Acoustic port | Skin/through-board | (0,0) | Ø0.9 mm placeholder | Requires datasheet and acoustic validation |
| MIC1 | Inward | (0,0) | 4.0 x 3.0 mm | Matches current microphone class, orientation TBD |
| MIC1 local passives | Inward | around (-4.1,2.5) and (4.1,2.5) | 0603 class | Planning only |
| Contact pads | Skin | radius 19.4 mm, 8 positions at 45 degree spacing | 4.0 x 1.25 mm each | Optional expansion concept |
| Rubber perimeter seal | Skin edge | mean radius about 22.7 mm | about 1.1 mm radial width in concept | Requires material and compression design |
| Optional thermal/contact target | Skin | (-9.5,9.5) | Ø4.0 mm target circle | Optional/DNP |
| Optional B2 front-end zone | Inward | (-8.5,-10.5) | 9 x 9 mm zone | DNP expansion placeholder |
| Optional TMP117 | Inward | (-13.0,7.5) | 2.2 x 2.2 mm | Optional/DNP |
| Flex landing | Inward | (0,18.0) | 12 x 4 mm | Planning envelope; connector not selected |
| Test access | Inward | x 5.5/8.0/10.5, y -14.5 | small pads | Count and pitch TBD |

### Compute/display board, 44 mm target diameter

| Item | Side | Center or geometry | Envelope used in diagram | Status |
|---|---|---:|---:|---|
| Circular display module | User | (0,1.0) | Ø36.0 mm assumed | Supplier envelope unverified |
| Circular active glass | User | (0,1.0) | Ø32.4 mm assumed | Supplier envelope unverified |
| Square development-display comparison | User | (0,1.0) | 20 x 20 mm dashed comparison | Not final product evidence |
| ESP32-S3 module | Inward | (0,-4.5) | 18 x 25.5 mm planning envelope | Verify against datasheet/module drawing |
| ESP32 antenna strip | Inward/bottom | (0,-15.4) | 18 x 3.4 mm planning zone | Exact antenna/keepout geometry must follow module guidance |
| RF keepout | Bottom perimeter around projected antenna center | sector centered around (0,-15.4), radius about 8.5 mm in diagram | no copper/metal/battery/flex | Planning assumption pending exact RF design; overlaps assumed display projection and remains unresolved |
| R40 | Inward | (7.4,-11.6) placeholder | 0603 class | Not final until IO4 pin location is mapped |
| MIC2 | Inward/right perimeter | (17,-2.5) | 4.0 x 3.0 mm | Leading noise-reference candidate, unvalidated |
| Noise aperture/mesh | User/right perimeter | (19.2,0) | 2.4 x 4.2 mm planning aperture | Enclosure acoustic design unresolved |
| USB-C | Inward/left perimeter | (-19,-4) | edge connector envelope | Access/orientation unresolved |
| microSD | Inward/upper-right perimeter | (11.5,17.5) | edge connector envelope | User versus service access unresolved |
| Flex connector | Inward/upper perimeter | (-4,16.5) | 10 x 4 mm | Connector not selected |
| Battery interface | Inward/right | (17,5) | 3.5 x 5.5 mm | Connector/interconnect not selected |
| Battery zone below board | Internal sandwich/right | (14,0) | 10 x 20 mm envelope | Capacity and supplier cell unresolved |
| Status LEDs | User/top rim | x -5.5/0/5.5, y about 20 | 0603/light-pipe zone | Light path unresolved |
| Service/test pads | Inward/lower-right | around x 10-14.6, y -8.8 | small pads | Count/pitch TBD |

## 5. Hard-constraint hierarchy

| Priority | Constraint | Consequence |
|---:|---|---|
| 1 | Central chest acoustic path must remain open and unobstructed | Battery, metal, flex, testpoints, silkscreen, and components cannot violate the acoustic cavity/port keepout |
| 2 | ESP32 antenna perimeter and copper keepout must be preserved | Antenna location anchors one perimeter sector; battery/metal/display/flex cannot occupy it |
| 3 | Skin-contact surface must be ergonomic and sealed | Rubber rim, contact pads, and recess geometry outrank cosmetic component symmetry |
| 4 | Electrical power integrity and decoupling remain local | Do not spread ICs/passives purely for visual symmetry |
| 5 | Display must be user-facing and readable | The user side is display-dominated; other user-side elements need a reason to exist |
| 6 | Battery needs retention, swelling allowance, thermal review, and RF/acoustic clearance | Capacity and shape cannot be chosen only because the pocket looks convenient |
| 7 | USB-C/microSD access must be mechanically real | If the enclosure cannot expose them cleanly, classify them as service-only or remove them from the product variant |
| 8 | Reset/Boot are service/debug controls | They must not dictate user-interface ergonomics |
| 9 | Test access is required but should migrate from headers to pads/fixtures | Dev-kit headers are not final product architecture |
| 10 | Visual symmetry is desirable but subordinate | Radial placement may be justified, but not at the expense of acoustics, RF, power, assembly, or inspection |

## 6. Variant comparison

| Variant | Description | Strengths | Main cost or risk | Recommendation |
|---|---|---|---|---|
| A: acoustic-first product core | Chest mic, noise-reference mic, compute/display, battery, USB-C charging, microSD if it fits; no contact-sensor expansion pads | Lowest acoustic and ergonomic complexity; best first physical validation target | Does not prove multimodal expansion path | Recommended first physical prototype |
| B: acoustic core plus optional B2 provisions | Adds perimeter contact pads, optional thermal target, and reserved front-end zone while remaining DNP by default | Preserves product/research expansion without forcing population | Perimeter/seal/hygiene/governance complexity; front-end zone may compress flex/test placement | Recommended paper architecture target, not first population |
| C: development-friendly product-leaning puck | Keeps more testpoints, service access, debug visibility, and easier USB/microSD access | Faster bring-up and debugging | Less elegant enclosure, more openings, higher mechanical complexity | Useful as a prototype variant between dev kit and product |

The recommended sequence is **A first for physical validation, B as the architecture reservation, and C only as a temporary development variant**. Do not populate ECG/temperature expansion merely because the space is reserved.

## 7. Flex and net allocation strategy

The flex should carry the minimum necessary signals. Display SPI stays local to the compute/display board because the display is mounted there.

| Flex group | Candidate signals | Placement/routing rule |
|---|---|---|
| Power/ground | 3V3_MIC or sensor rail, GND, possibly VBAT/charge-control depending final power partitioning | Multiple grounds/returns; keep current loops short |
| PDM microphone | PDM_CLK, PDM_DATA, microphone select/control as required | Pair with adjacent ground returns; avoid antenna keepout and acoustic cavity; R40 stays near ESP32 source pin |
| Optional I2C | SDA/SCL for TMP117 or expansion sensors | DNP/optional; route with ground return and avoid noisy flex segments |
| Optional ECG/front-end | SPI/control or electrode-front-end digital signals only if the B2 zone is populated | Must be reviewed as an isolated expansion architecture before any human-contact experiment |
| Test/control | Reset/boot/test enable or small number of service lines | Prefer testpads/fixture access over large headers. IO45/IO46 strapping states must remain correct if either is used. |
| Reserved | One or two spare lines if connector cost/width permits | Do not fill the flex with unnecessary high-speed lines |

Preferred routing: perimeter path opposite or away from the battery pocket and outside the RF keepout. If a metal-midframe cutout becomes necessary, it requires rounded protected edges, insulation/edge protection, strain relief, no sharp metal contact, and no assembly pinch point.

## 8. Noise-reference microphone decision matrix

| Placement | Acoustic logic | Ergonomic risk | Electrical/mechanical risk | Current verdict |
|---|---|---|---|---|
| Outward-facing near display edge | Best intuitive environmental-noise reference | Could be blocked by hand if aperture is small | Display metal/enclosure interaction; aperture design needed | Leading candidate when combined with obvious multi-hole mesh |
| Side-facing behind mesh/multi-hole rim | Good ambient access and harder to fully cover | Orientation may be inconsistent in hand | Requires visible mesh design and moisture/debris control | Strong alternative; may be same physical zone as leading candidate |
| Internal between boards | Protected from touch | May capture structure-borne noise rather than environmental noise | Acoustic coupling uncertain; hard to validate | Not leading candidate |
| Sensor board | Close to chest mic electrically/acoustically | Risks hearing too much chest signal or skin-contact noise | Crowds the contact board and acoustic seal | Not leading candidate |

No noise-cancellation performance is claimed. This must be tested with physical A/B recordings.

## 9. Fit and collision review

The current planning envelopes show that a 44 mm compute/display board is extremely display-dominated. That is expected. The layout is plausible only because the ESP32 and most electronics are on the inward side while the display occupies the outward side. Important unresolved fit issues:

1. Circular display module envelope is assumed at Ø36 mm. Neither the earlier 40 mm compute-board concept nor the 44 mm target is confirmed to fit a real supplier module. If the real module is wider, the 44 mm board may fail or leave no perimeter for LEDs, microphone aperture, USB-C, and microSD.
2. The ESP32 planning envelope fits the 44 mm circular board only because it is vertically oriented near the bottom perimeter. The projected antenna keepout already overlaps the assumed circular display envelope in the planning diagram, so display backing metal, board-edge clearance, antenna-keepout growth, and flex routing are explicit unresolved collisions.
3. Battery pouch size is not capacity-validated. A 10 x 20 mm pocket is a visual planning envelope, not a runtime solution.
4. microSD and USB-C edge access may conflict with a small circular enclosure. They may need to become service-only or use custom orientation.
5. The optional B2 front-end zone on the sensor board is spatially plausible but not electrically or mechanically validated.
6. Exact component collisions cannot be dispositioned until real footprints and supplier display/battery/connector models are used.

## 10. Validation gates before schematic/layout freeze

| Gate | Required evidence |
|---|---|
| Display envelope | Supplier drawing or caliper measurement for circular GC9A01 module and comparison square ST7789 module |
| RF | ESP32 antenna keepout drawn from module guidance with battery/metal/display/flex installed in the massing model |
| Acoustic cavity | Microphone datasheet review, port/recess dimensions, gasket compression, mesh/aperture concept, and A/B audio recordings |
| Noise-reference mic | A/B recordings comparing outward near-display, side mesh, internal, and sensor-board positions if feasible |
| Battery | Supplier cell dimensions/capacity/protection, swelling allowance, retention, charge/discharge temperature behavior |
| Thermal | T1 insulated-battery test before any controlled coupling to metal spreader |
| Flex | Connector selection, pin count, ground-return map, bend radius, strain relief, assembly order, and cutout/perimeter decision |
| Mechanical/enclosure | Rubber rim compression, electrode/contact exposure, USB/microSD access, LED light pipes, mesh visibility, drop/retention concept |
| DFM/assembly | Real footprint placement collision review, assembly side strategy, panelization/fiducials, inspection/rework access |
| Safety/governance | Educational/research positioning maintained; no human-contact optional front-end activation without separate review |
| Regulatory future-proofing | Controlled claims/features matrix, design-input IDs, material/supplier records, skin-contact inventory, software/firmware versioning, and change-control notes as described in `docs/asculto-fda-futureproofing.md` |
| Biocompatibility/material preparation | Exact rubber seal, mesh, adhesive/coating, electrode/contact, and skin-adjacent material records before enclosure freeze; no biocompatibility claim |
| Human-factors preparation | Display/LED meaning, placement instructions, service-control access, labels, grip/occlusion observations, and packaging/instruction drafts as design inputs |
| Software/cybersecurity preparation | Firmware acquisition settings, update behavior, wireless behavior, AI/model identity, data schema, and version-control evidence |

## 11. Immediate ProtoFlow implementation instruction

ProtoFlow should not continue the stale one-face recovered board. It should treat the existing Rev A board as reference evidence and implement the two-board target as a fresh placement-first exercise. The overnight prompt is stored at `docs/protoflow-twoboard-overnight-prompt.md` once copied into this repository or attached separately. Its most important constraints are: snapshot before mutation, no silent board rebuild, measured diagrams, variant comparison, exact flex/net allocation, controlled connector/shell-pad disposition, regulatory future-proofing design inputs, stop rather than silently expand, and no routing until the target placement is stable.

## 12. What this plan does not claim

- No acoustic performance or noise-cancellation efficacy.
- No thermal benefit from the metal sandwich.
- No final battery runtime or capacity.
- No final display fit until supplier dimensions are measured.
- No final RF performance.
- No final manufacturability or assembly approval.
- No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claim.
