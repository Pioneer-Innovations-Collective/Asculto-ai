# Asculto battery type, placement, and thermal architecture

Date: 2026-12-27
Status: engineering architecture analysis for concept selection. Educational and research prototype only. No clinical, diagnostic, safety, regulatory, medical-device, or human-contact safety claims.
DeepSeek first-pass drafting cost: $0.002487. DeepSeek output reviewed and edited by Devin before inclusion.


Scope note: Items marked **Fact** are taken from the Rev A hardware specification and PCB power architecture. Items marked **Estimate** or **Calc** are engineering inferences to be confirmed by measurement. No clinical, diagnostic, regulatory, medical-device, or human-contact safety claims are made here. The "battery-only, USB disconnected" posture is an engineering isolation state, not a safety claim.

## 1. Battery Type and Chemistry

Rev A is constrained to a single-cell Li-ion/LiPo source at VBAT 3.0 to 4.2 V, feeding a BQ24074 power-path charger (up to 1.5 A) and MAX17048 gauge, with a direct single-cell to LDO architecture and no buck-boost (**Fact**). Any chemistry outside the 3.0 to 4.2 V single-cell window is not a drop-in for Rev A because charger thresholds and gauge model would need rework.

| Chemistry / form | Voltage window | Fit with Rev A | Engineering notes |
|---|---|---|---|
| Li-ion pouch (LCO/NMC) | 3.0 to 4.2 V | Direct match | Flat, conforms to puck volume, requires mechanical support against swell; no rigid can (**Estimate**) |
| Li-ion cylindrical (14500 / 18650) | 3.0 to 4.2 V | Direct match electrically | Rigid can and vent path, but fixed geometry and height; 14500 is the compact candidate (**Estimate**) |
| LiFePO4 | ~2.5 to 3.65 V | Not drop-in | Different charge profile and gauge model; would require BQ24074 setpoint and MAX17048 model changes (**Estimate**) |
| NiMH / primary coin | 1.2 V / ~3 V | Not compatible | Different charger topology or non-rechargeable; cannot meet 300 mA continuous load in coin form (**Estimate**) |

For prototype work, stay with single-cell Li-ion/LiPo pouch or a 14500 cylindrical. Pouch maximizes volume utilization in a puck; cylindrical gives a rigid, vented package at the cost of geometry.

### First-pass volumetric sizing screen

Small pouch-cell energy density is cell- and packaging-dependent. For concept screening only, use a rough 250 to 350 Wh/L range rather than a supplier claim. A full 48 mm diameter by 3 mm thick circular volume is about 5.4 cm3, which corresponds to roughly 1.35 to 1.9 Wh, or about 365 to 515 mAh at 3.7 V nominal, if the entire circular layer were battery. A peripheral pocket using only 25 to 35 percent of that layer would be closer to 90 to 180 mAh before additional packaging and retention penalties. This is the central sizing tension: a visually small side battery cannot be assumed to provide multi-hour operation. Capacity target, puck diameter, thickness, and whether the battery sits behind the display must be decided together.

## 2. Placement Options

Hard constraints from the facts file:
- Central chest-facing microphone recess/port and acoustic cavity must remain open and unobstructed (**Fact**).
- No battery, metal, USB cable loop, or enclosure rib under the ESP32 antenna (**Fact**).
- Two-board coaxial stack: circular skin-contact acoustic board, circular compute/display board, enclosure rings, short flex interconnect (**Fact**).
- Bryan notes sandwiching is mechanically easy but thermals may suffer unless the assembly does not get hot (**Fact**).

| Option | Description | Pros | Conflicts / risks |
|---|---|---|---|
| A. Offset pouch on compute board side | Battery placed off-center on the compute/display board, clear of antenna keepout | Keeps central acoustic cavity open; uses existing board area; matches sandwich concept | Must clear ESP32 antenna keepout; adds heat under display; thickness stack-up (**Estimate**) |
| B. Annular / ring cell around acoustic center | Battery forms a ring around the central port | Preserves acoustic center inherently | Custom cell, high NRE, limited suppliers; ring geometry may still intrude on antenna keepout (**Estimate**) |
| C. Perimeter pouch on acoustic board | Battery on outer ring of skin-contact board | Leaves center open; balanced mass | Near skin-contact side, so thermal path to skin is direct; must avoid mic port and cavity (**Estimate**) |
| D. Tethered / remote pack | Battery off-puck via flex or cable for bench prototype | Removes all keepouts and thermal coupling for first bring-up | Not the product form factor; USB cable loop must still stay out of antenna keepout (**Estimate**) |

Option A is the most practical prototype direction. Option B is a product-phase option only if cell sourcing is viable. Option D is useful for early bench validation before mechanical integration.

## 3. Thermal Analysis

Primary on-board heat sources (**Estimate** based on Rev A architecture):
1. LDO dissipation from direct single-cell to 3V3_MAIN. Calc: `P = (VBAT - 3.3 V) * I`. At VBAT 4.2 V and 300 mA continuous: ~0.27 W. At 450 mA peak: ~0.41 W. At VBAT 3.7 V and 300 mA: ~0.12 W. This is the dominant steady-state heat source.
2. BQ24074 charger at up to 1.5 A (**Fact** for current rating). Charging heat is relevant during charge, but the measurement posture is USB disconnected/interlocked (**Fact**), so charge heat is out of the measurement thermal case.
3. ESP32-S3, microSD, display, LEDs, and digital pullups are the dominant variable loads (**Fact**); their heat adds to the LDO load transiently.

Key thermal observations (**Estimate**):
- Direct single-cell to LDO has poor efficiency at high VBAT. Waste heat is largest at 4.2 V and peak load, so thermal validation should test at top-of-charge voltage, not nominal.
- LDO dropout: 3V3_MAIN cannot regulate once VBAT approaches 3.3 V plus LDO dropout (roughly 3.4 to 3.6 V depending on part). The bottom of the cell capacity is largely unusable, which reduces run time and concentrates energy draw in the upper SOC range.
- Sandwiching two boards with enclosure rings traps heat. The compute board and battery should be thermally separated from the LDO, and the LDO should be placed with a copper pour or thermal vias toward a non-skin-facing surface.
- Skin-contact side: treat heat as a comfort and enclosure-temperature engineering concern, not a safety claim. Keep battery and LDO away from the skin-facing acoustic board where geometry allows.
- Li-ion operating window is typically 0 to 45 C charge and -20 to 60 C discharge (**Estimate**, cell-dependent). Battery temperature should be monitored or bounded during validation.

Mitigations to evaluate (**Estimate**):
- Place LDO and battery on opposite sides of the compute board or on separate boards.
- Add thermal vias and copper pour under LDO; avoid placing the pouch directly over the LDO.
- Derate BQ24074 charge current below the 1.5 A ceiling if charge temperature rise is excessive.
- If thermal or headroom limits are hit, a buck-boost regulator in the next rev would cut LDO dissipation and extend usable cell range.

## 4. Recommended Prototype Direction

1. **Chemistry and form**: single-cell Li-ion/LiPo pouch, 3.0 to 4.2 V, sized to the puck volume. Keep 14500 cylindrical as a fallback if pouch support or sourcing is a problem (**Estimate**).
2. **Placement**: Option A, offset pouch on the compute board side, positioned to keep the central acoustic cavity and mic port fully open and to stay outside the ESP32 antenna keepout (**Fact** constraints, **Estimate** placement).
3. **Thermal layout**: keep battery and LDO physically separated; route LDO heat to the non-skin-facing side; add a battery NTC or temperature sense if the board revision allows, since MAX17048 alone does not provide cell temperature (**Estimate**).
4. **Measurement posture**: validate in the battery-only, USB disconnected/interlocked state per the spec (**Fact**). Keep USB cable loops out of the antenna keepout during any bench work (**Fact**).
5. **Architecture**: retain BQ24074, MAX17048, and direct LDO for Rev A to stay consistent with the facts file (**Fact**). Flag buck-boost as a Rev B candidate if thermal or low-VBAT dropout gates fail (**Estimate**).

## 5. Validation Gates

| Gate | Test | Pass criterion | Type |
|---|---|---|---|
| G1 Keepout / geometry | 3D CAD check of battery vs central acoustic cavity, mic port, and ESP32 antenna keepout | No battery or metal in antenna keepout; acoustic center fully open | Fact-driven |
| G2 Thermal, continuous | 300 mA continuous load at VBAT 4.2 V in enclosure, USB disconnected | LDO and battery temperature rise within cell and enclosure limits; no skin-side hot spot beyond comfort target | Estimate, to be defined |
| G3 Thermal, peak | 450 mA peak load at VBAT 4.2 V | Temperature rise acceptable; LDO within rating | Estimate |
| G4 Low-VBAT behavior | Sweep VBAT down to 3.0 V at 300 mA | Document 3V3_MAIN dropout point and usable capacity | Calc-driven |
| G5 Charge | BQ24074 charge at target current, USB connected (non-measurement state) | Charge current and temperature within cell limits | Fact-driven |
| G6 Gauge accuracy | MAX17048 SOC vs discharge curve | SOC error within target across 3.0 to 4.2 V | Estimate |
| G7 Mechanical | Swell allowance, drop, flex interconnect clearance | No interference with acoustic cavity or antenna keepout | Estimate |
| G8 Isolation posture | Verify USB disconnect/interlock for measurement mode | Measurement mode is battery-only | Fact-driven |
| G9 RF | Antenna check with battery installed | No degradation beyond target | Fact-driven keepout, estimate threshold |

Open items to close before layout freeze: battery capacity target vs run time, skin-side temperature comfort target, whether an NTC is added, and whether buck-boost is pulled into Rev A or deferred to Rev B.

## 6. Bryan's Metal Heat-Spreading Sandwich Direction

Bryan's proposed product stack is a valid architecture candidate: one board, rubber or thermally insulating material, battery, one or two thin metal covers, then the second board with the screen. The metal would act as an internal heat spreader and structural or exterior premium surface, while a flex interconnect passes through a cutout or perimeter channel.

This direction should be implemented as controlled thermal zones rather than a simple conductive stack:

1. **Compute heat zone**: charger, LDO, ESP32-S3, display, and microSD generate heat on the compute/display board.
2. **Heat-spreading zone**: thin aluminum or stainless metal spreads heat laterally and toward the enclosure perimeter. Aluminum is the better thermal conductor; stainless is stronger but much less conductive. Surface finish, corrosion, cost, stiffness, and RF behavior remain selection inputs.
3. **Battery buffer zone**: the battery needs mechanical retention and protection, but it should not be hard-coupled to a hot plate until measurements show the plate remains near ambient during worst-case operation. Foam, rubber, or a controlled air gap can provide the initial buffer.
4. **Skin-side isolation zone**: the sensor board, acoustic cavity, contact sensors, rubber rim, and skin-facing surface should be insulated from compute heat wherever possible.

The metal layer can mean three different things, and they must not be conflated:

| Metal role | Advantage | Main unresolved risk |
|---|---|---|
| Internal heat spreader only | Lowest product-design commitment; easiest to test and remove | May not move enough heat to the exterior |
| Structural midframe | Adds rigidity, alignment, and premium feel | Can transmit mechanical noise into the acoustic system |
| Exterior shell or visible perimeter | Best heat rejection and premium industrial-design potential | Exterior touch temperature, corrosion, antenna detuning, and assembly complexity become critical |

### Cutout and flex routing

The preferred first concept keeps the battery and metal layers peripheral and routes the board-to-board flex along the opposite perimeter, avoiding a cutout entirely. If a wider metal midframe is selected, the flex cutout becomes mandatory and must include rounded edges, insulation or edge protection, strain relief, no sharp metal contact, and no pinch point during assembly. The cutout must also stay outside the ESP32 antenna keepout.

### Critical interpretation of the cooling idea

A metal cover does not automatically keep the battery cold. It only helps if the heat-flow path leads away from the battery toward a cooler exterior surface. If the same metal is coupled to the charger, LDO, ESP32, or display without a thermal break, it can carry heat into the battery. The correct prototype plan is therefore to test both variants:

- **Variant T1, insulated battery**: battery mechanically retained but thermally buffered from the metal heat spreader.
- **Variant T2, controlled battery coupling**: battery coupled to the metal through a thin compressible thermal interface only after T1 temperature measurements show the metal is cooler than the battery during operation.

### Additional validation gates for the metal sandwich

| Gate | Evidence required before design freeze |
|---|---|
| Exterior temperature | Temperature map of visible or touchable metal during continuous load and charging states |
| Battery temperature | Cell-surface temperature compared with ambient and compute-board temperature |
| RF behavior | Antenna performance with final battery, metal, flex, and enclosure massing installed |
| Acoustic noise | A/B recordings with and without metal midframe, spacer compression, and battery installed |
| Mechanical noise | No rattling, drumming, or structure-borne noise path that degrades microphone recordings |
| Assembly | Flex cutout edge protection, connector access, cell replacement or service decision, screw/adhesive/ultrasonic closure plan |
| Corrosion and finish | Metal alloy and finish selected for sweat, humidity, handling, and cleaning exposure without claiming biocompatibility |

### Product recommendation

Use the metal heat-spreading sandwich as the leading industrial-design concept, but treat it as a testable thermal/mechanical variant, not as a validated thermal solution. The immediate next experiment is a non-electrical massing and thermal mock-up with representative heat sources, temperature sensing, interchangeable spacer thicknesses, and removable metal plates. Only after that evidence exists should the two-board PCB outline, battery shape, enclosure thickness, and flex cutout be frozen.

