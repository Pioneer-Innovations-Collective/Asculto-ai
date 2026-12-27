# Asculto Rev A placement and DFM audit

Date: 2026-12-27
Status: placement and production-readiness audit for the canonical repository PCB. Educational and research prototype only. No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claims.
DeepSeek first-pass drafting cost: $0.004287. DeepSeek output reviewed and edited by Devin before inclusion.

![Placement orientation and production-density audit](renders/asculto-placement-orientation-audit.png)

## Recommendation

**Candidate for educational/research dev-kit prototype release review only.** Rev A is plausible for top-side active PCBA as a development kit, but it is not yet assembler-approved. It requires supplier-specific DFM, rework, panelization, and process review plus the gates below. It is **not production approval** and **not a product-ergonomic final form**. Do not force final product ergonomics onto the dev-kit board. Do not treat 90-degree passive rotation as a production defect.

Canonical board: the KiCad project in the Asculto-ai repository, not the recovered ProtoFlow board. The pcb-work project and repo PCB have identical SHA-256 hashes. The repo board already includes the display header, compact two-sided 60 x 45 mm placement, full routing, fabrication package, antenna keepout, and zero-error DRC/ERC evidence.

Scope limitation: educational/research prototype only. No clinical, diagnostic, regulatory, medical-device, or human-contact safety claims.

## Confirmed facts and baseline metrics

| Area | Confirmed metric |
|---|---|
| Active assembly | 68 active non-testpoint footprints, all on front. Back side has 27 DNP optional-sensor footprints and 25 testpoints. Total footprint count 122 includes DNP/testpoints. |
| Assembly intent | Top-layer-only active assembly is intentional and favorable for JLCPCB PCBA cost. It is not a production flaw. |
| Passive rotation | All passives are axis-aligned at 0/90/180/270 degrees. No arbitrary angles. |
| Resistors | 35 total: 19 horizontal modulo 180, 16 vertical modulo 180. Active resistors: 28 total, exactly 14 horizontal and 14 vertical, 50 percent vertical. |
| Capacitors | 35 total: 13 horizontal modulo 180, 22 vertical modulo 180. Active capacitors: 20 total, 7 horizontal and 13 vertical, 65 percent vertical. |
| LEDs | D1-D4 are all 90 degrees, consistent. |
| Dense spacing | 13 unique active same-side passive/component pairs are below 0.25 mm geometry clearance, all on front. 18 unique active same-side pairs are below 0.40 mm. 34 unique active same-side pairs are below 0.50 mm. |
| Back DNP spacing | C45-R43 overlap is about -0.01 mm in geometry screening. Several approximately 0.49 mm gaps. |
| Edge proximity | R7 and R20 are about 0.25 mm from the left board edge by geometry bounding box. R29 is about 0.25 mm from the bottom edge. C37 is about 0.25 mm from the left edge but is DNP. |
| Fabrication geometry | 0.127 mm minimum clearance, necked tracks, dense small vias, and 45 warning-level DRC items already documented. |
| Antenna keepout | Canonical board has a 4-layer antenna keepout at x 100-122, y 100-103.56. The ProtoFlow recovered board antenna-keepout problem does not apply. |

Spacing screening method: geometry bounding-box nearest-neighbor screening is conservative and is not a DRC violation metric. It includes footprint graphics and does not represent assembler-specific rules.

Exact pairs below 0.25 mm, all front: U5-C31 -0.10, U4-C10 -0.05, R48-C48 -0.01, R49-R48 -0.01, U1-C21 0.02, U7-C5 0.02, C24-U4 0.04, U5-C30 0.05, C2-U3 0.11, C2-C3 0.12, C8-C31 0.15, U5-C9 0.19, C8-U5 0.20 mm.

Additional pairs below 0.40 mm: R29-U2 0.28, C32-D1 0.32, C32-U5 0.33, C2-C4 0.34, J4-R28 0.37 mm.

## Non-issues and do not count as defects

- **90-degree passive rotation is not itself a production defect.** Pick-and-place machines can handle 90-degree rotations. Mixed orientation mainly affects consistent inspection, rework readability, local grouping, and thoughtful layout quality. Polarized parts require correct and clear orientation more than nonpolarized passives require cosmetic consistency.
- **Top-side-only active assembly is intentional.** The 27 back-side optional-sensor footprints are DNP and the back-side testpoints are not active assembly. This is favorable for JLCPCB PCBA cost.
- **Intentional connector/module edge overhang is not a defect.** J1 USB-C, J2 microSD, J3 battery connector, and U1 ESP32 antenna/module geometry intentionally overhang or sit at edges.
- **The canonical antenna keepout is present.** Do not apply the ProtoFlow recovered-board antenna-keepout issue to the canonical repo board.
- **DNP optional-sensor parts should not drive primary Rev A production decisions** unless the DNP sheet is populated. This includes U8 ADS1292R, U9 TMP117, most ECG analog passives, D5-D7, and C41.
- **Tight IC-decoupling proximity can be intentional and electrically desirable.** Do not blindly increase spacing.

## Real production and release risks

1. **Supplier-specific assembly and rework risk from dense placement.** The 13 pairs below 0.25 mm and 18 pairs below 0.40 mm require supplier DFM and rework review. The 34 pairs below 0.50 mm show overall dense escape-driven placement. This is not a DRC violation metric, but it is an assembler-specific risk.
2. **Back-side DNP optional-sensor sheet has a real geometry issue if populated.** C45-R43 is about -0.01 mm overlap, and several approximately 0.49 mm gaps exist. The sheet is less dense generally, but these must be dispositioned before populating the DNP sheet.
3. **C41 placement is wrong for the ECG sheet if U8 is populated.** C41 in the canonical board is not beside fuel gauge U7. It is DNP on back near the optional ADS1292R area. Pad-center distance from U8 pin 11 is about 3.84 mm for C41 pad 1 and 5.41 mm for pad 2. If the ECG sheet is ever populated, move C41 directly adjacent to U8 pin 11.
4. **Edge-part depanelization and rework review.** R7 and R20 are about 0.25 mm from the left edge. R29 is about 0.25 mm from the bottom edge. C37 is also about 0.25 mm from the left edge but is DNP. These are depanelization/rework review items.
5. **Enclosure retention is unresolved.** The compact board lacks corner mounting holes because connector, antenna, and acoustic perimeter use is crowded. Enclosure retention remains unresolved.
6. **Aggressive manufacturing geometry.** The board has 0.127 mm minimum clearance, necked tracks, dense small vias, and 45 warning-level DRC items already documented. Zero-error DRC/ERC evidence does not eliminate the need for fab and assembly disposition of these warnings.
7. **Dev-kit interfaces are not final product interfaces.** MIC1/MIC2 are front active parts at x 127/132, y 130. This is acceptable for a dev kit but not the final ergonomic skin-contact architecture. J6 is a 2.54 mm development header near the right edge. It is appropriate for display firmware testing but not a final product interconnect or ergonomic enclosure solution.

## Dev-kit versus product conclusions

Bryan observed many passives are rotated 90 degrees and placement may not be ideal for production. Bryan correctly sees the board as a dev kit, not product ergonomics. The rotation finding is confirmed, but it is not a production defect by itself. The placement is dense and escape-driven, with intentional top-side active assembly and intentional tight decoupling near ICs.

The product direction is separate: an ergonomic sensor/contact board plus a main compute/display board joined by flex, informed by enclosure internal and external design. The existing dev-kit board should not be forced into final product ergonomics. The documented battery and thermal direction remains: protected single-cell pouch candidate, insulating spacer, thin metal heat-spreading cover/midframe as a testable thermal path, flex perimeter route or protected cutout, and antenna, acoustic, RF, and mechanical validation required.

## Measured layout-planning practice and target-layout evaluation

The 2D footprint-area approximation should remain a standard development-planning artifact, but it must be read as a measured planning diagram rather than as a recommendation that the current placement is optimal. The updated audit diagram includes a 10 mm reference grid plus board dimensions. The canonical fabrication-outline centerline is 60.0 mm by 45.0 mm in the KiCad geometry. Footprint rectangles are KiCad drawing bounding boxes, not exact physical package outlines, because they can include pads, courtyard graphics, silkscreen, connector overhang, or module antenna geometry.

Key drawing bounding boxes and centers, in millimeters, measured relative to the upper-left board boundary:

| Reference | Function | Drawing bbox width x height | Center x,y | Placement interpretation |
|---|---|---:|---:|---|
| U1 | ESP32-S3-WROOM-1-N8R8 | 19.55 x 26.43 | 12.0, 9.9 | Edge placement is intentional for the antenna keepout, electrically valid for the dev kit, and visually unnatural as product ergonomics. |
| MIC1 | Primary chest-facing acoustic microphone candidate | 3.88 x 4.25 | 27.3, 30.4 | Dev-kit acoustic test location, not final recessed skin-contact geometry. |
| MIC2 | Noise-reference microphone candidate | 3.88 x 4.25 | 32.3, 30.4 | Dev-kit acoustic comparison location, not final noise-reference placement. |
| J1 | USB-C | 10.45 x 8.64 | 8.0, 41.4 | Edge access is a hard mechanical constraint for cable insertion. |
| J2 | microSD | 15.97 x 17.27 | 53.1, 8.6 | Edge access is a hard mechanical constraint for card insertion and removal. |
| J3 | Battery connector | 7.95 x 6.25 | 59.8, 38.5 | Edge/service access is useful on a dev kit, but final product integration should avoid a loose external connector paradigm. |
| J4 | UART/debug header | 15.49 x 2.75 | 42.8, 42.5 | Development-only access, not final product interface. |
| J6 | Display header | 3.59 x 21.37 | 53.0, 28.3 | Development display testing interface, not final display interconnect. |
| SW1/SW2 | Reset and boot | 7.55 x 5.35 each | 22.8/30.6, 41.5 | Service/debug controls, not menu buttons. They should not define final product UI ergonomics. |

Target-layout evaluation should use a hard-constraint hierarchy rather than treating all current positions as equally fixed:

| Element | Hard constraints | Flexible decisions | Dev-kit versus product interpretation |
|---|---|---|---|
| ESP32 antenna/module | Antenna edge or keepout boundary, continuous ground/RF rules, no metal or battery under antenna | Which edge, orientation, distance to display and battery, enclosure opening | Edge placement is electrically correct on the dev kit even if it looks unnatural. Product layout must preserve RF clearance first. |
| USB-C | Cable insertion axis, connector shell access, ESD part close to connector, strain relief | Edge selection, vertical/horizontal orientation, whether charging-only in product | Must remain accessible for development. Product may relocate or simplify depending on enclosure and isolation policy. |
| microSD | Card insertion/removal clearance and enclosure slot | Edge selection, whether user-accessible in product | Dev-kit feature. Product may make it service-only or omit external access. |
| Buttons | Mechanical accessibility, no accidental presses, boot/reset function availability | Exact edge/corner location, recess, differentiation, whether hidden service controls | Reset/Boot are debug/service controls, not menu buttons. They should not drive the final user-interface layout. |
| LEDs | Visible status without light leakage into acoustic/contact areas | Position, color, light pipe, whether hidden behind enclosure | Should be purposeful status indicators, not decorative center-board clutter. Product enclosure can use light pipes. |
| Microphones | Acoustic port path, gasket/seal, skin-contact noise isolation, no blocked aperture | Which board, recessed aperture, perimeter seal, mesh geometry, noise-reference direction | Product-defining ergonomic constraints. Do not copy dev-kit MIC1/MIC2 placement into the final product. |
| Display | User-facing visibility, cable/flex route, backlight power, mechanical stack | Circular versus square module, board-to-board interconnect, height and bezel | J6 is a development header only. Final product display needs a mechanical and flex-interconnect decision. |
| Battery | Protection, thermal separation, swelling allowance, retention, serviceability, no antenna/acoustic blockage | Pouch dimensions, peripheral versus display-side pocket, insulating spacer, heat-spreading cover | Product architecture decision already documented in the battery/thermal analysis. |
| Debug/test access | Firmware bring-up and production test access | Testpoint grid, pogo pads, edge connector, hidden service header | Dev-kit can expose headers. Product should use hidden testpoints or service fixture access. |

This hierarchy is the basis for the next critique loop: current placement shows what is electrically implemented, while target placement must explain why each user-facing or mechanically constrained element belongs where it does.

## Additional PCBA process gaps

These are production-readiness gaps independent of rotation:

- **No fiducials are present.** No footprint reference begins with `FID` or `FD`. For machine assembly, especially panelized assembly, fiducial strategy must be reviewed with the assembler.
- **No tooling or mounting holes are present.** This affects both panelization/fixturing and enclosure retention. They are separate problems and should not be conflated.
- **No panelization or tooling-strip definition is present in the canonical PCB.** The 60 x 45 mm board is small enough that assembler panel requirements, rails, fiducials, breakaway method, and edge clearance should be settled before production-style PCBA.
- **Mixed surface-mount and through-hole assembly is present.** Active `HDR-TH` or `CONN-TH` footprints include J4 UART/debug, J6 display, and J3 battery. J5 and JP1 are also through-hole but DNP. This is acceptable for a development kit, but it adds assembly process complexity and is not the right final product interconnect strategy.


## Rev B remediation actions

1. **Do not perform a global rotation remediation.** Keep passives axis-aligned at 0/90/180/270 degrees. Use Rev B review only for local grouping, inspection consistency, rework readability, and clear polarized-part orientation.
2. **Do not blindly increase all tight spacing.** Review supplier-specific assembly and rework rules. Prioritize disposition of the 13 pairs below 0.25 mm and the 18 pairs below 0.40 mm. Preserve intentional IC-decoupling proximity where electrically desirable.
3. **If the DNP optional-sensor sheet is populated, fix C45-R43** and review the approximately 0.49 mm gaps. If the sheet remains DNP, document that disposition.
4. **If the ECG sheet is populated, move C41 directly adjacent to U8 pin 11.** If the ECG sheet is not populated, keep C41 DNP and do not let it drive Rev A production decisions.
5. **Review edge parts for depanelization and rework.** Specifically review R7, R20, R29, and DNP C37. Record accepted or corrected edge clearance.
6. **Resolve enclosure retention in the product/mechanical direction.** Do not assume corner mounting holes can be added to the crowded dev-kit perimeter. Document retention method for the product architecture.
7. **Disposition the 45 warning-level DRC items and aggressive fab geometry** with the fabricator and assembler. Confirm capability for 0.127 mm minimum clearance, necked tracks, and dense small vias.
8. **Keep MIC1/MIC2 and J6 as dev-kit features.** Revisit microphone/contact geometry and display interconnect only in the separate two-board flex product architecture.

9. **Define the PCBA panel and process strategy.** Add or negotiate fiducials, tooling rails, breakaway method, panel orientation, and assembler-specific edge clearance before any production-style batch. Do not assume the single-board fabrication package answers assembly-panel requirements.
10. **Separate development connectors from product interconnects.** Keep J4/J6 style headers for development if useful, but do not carry 2.54 mm headers into the ergonomic product architecture without an explicit cost and mechanical justification. Use flex or board-to-board interconnect for the product variant.

## Validation and remediation gates

| Gate | Required evidence | Release condition |
|---|---|---|
| Gate 0: Scope lock | Release artifacts state educational/research dev-kit prototype release candidate only. No clinical, diagnostic, regulatory, medical-device, or human-contact safety claims. | Pass before external release. |
| Gate 1: Supplier DFM and rework | Supplier-specific assembly and rework rules reviewed against the 13 pairs below 0.25 mm, 18 below 0.40 mm, and 34 below 0.50 mm. Accepted or Rev B changes identified. | Pass or documented conditional acceptance for dev-kit PCBA. |
| Gate 2: Back-side DNP disposition | C45-R43 about -0.01 mm and approximately 0.49 mm gaps dispositioned. If ECG sheet populated, C41 moved adjacent to U8 pin 11 and optional-sensor sheet re-audited. | Pass if DNP sheet remains unpopulated or corrected before population. |
| Gate 3: Edge and depanelization review | R7, R20, R29, and DNP C37 reviewed for depanelization and rework. Intentional J1, J2, J3, U1 edge overhang accepted as intentional. | Pass with documented disposition. |
| Gate 4: Fabrication disposition | 0.127 mm minimum clearance, necked tracks, dense small vias, and 45 warning-level DRC items reviewed with fab and assembler. Zero-error DRC/ERC evidence retained. | Pass only with fab and assembly acceptance or remediation. |
| Gate 4b: PCBA process features | Fiducials, tooling/panelization, breakaway method, mixed SMT/THT process, and assembler edge-clearance requirements reviewed. | Required before production-style PCBA; can be a documented dev-kit exception for prototype assembly. |
| Gate 5: Mechanical retention | Enclosure retention unresolved issue closed or explicitly carried as product-development risk. Corner mounting holes not assumed on crowded dev-kit perimeter. | Pass for dev-kit release as documented risk; blocking for product release. |
| Gate 6: Product architecture transition | Separate ergonomic sensor/contact board plus main compute/display board joined by flex, enclosure internal/external design, protected single-cell pouch candidate, insulating spacer, thin metal heat-spreading cover/midframe as testable thermal path, flex perimeter route or protected cutout, and antenna/acoustic/RF/mechanical validation. | Required before any product-ergonomic or production claim. |
