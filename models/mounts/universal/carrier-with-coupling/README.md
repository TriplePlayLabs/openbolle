# Universal carrier with coupling

A round stick-on carrier for the openBolle device ([case v1](../../../case/v1/)) on any flat dashboard, held with 3M VHB tape. On top sits the long **coupling**: you press the device straight onto it and pull it straight off. No sliding, no magnet. The same coupling also fits the [Tesla mount](../../tesla/model-3-y-dashboard/).

![carrier](carrier.png)

## How it fits together

| bottom to top | what | how it holds |
|---|---|---|
| **carrier** | round (54 mm), flat underneath for VHB tape, with the same dovetail tongue and click nubs as the Tesla mount | taped |
| **coupling** | underneath a copy of the device's foot slot, on top a **sprung dovetail** | slides onto the carrier (or the Tesla mount) once and clicks there |
| **openBolle device** | unchanged | press on, pull off |

The device also fits straight onto the carrier without the coupling (slide and click, like on the Tesla mount).

The coupling's tongue is split lengthwise and each half sits on a thin leaf spring. Pressing the device down squeezes the halves in; once past the opening they spring back under the slot walls. At rest they press 0.18 mm against the slanted walls, which pulls the device down onto the coupling so it does not rattle. Estimated force: about 25 N on, 23 N off.

## Logo

Both parts carry the openBolle logo, recessed 0.6 mm (three 0.2 mm layers). Shape, slot and springs are unchanged.

- **Underside of the carrier:** the stacked logo (the openBolle mark above, `openbolle` below), 38.6 × 29.4 mm; the mark is 19 mm tall. It reads upright when you flip the carrier over towards you. The tape side stays flat, so first-layer adhesion and the VHB bond are unaffected apart from the logo area itself; the recesses are bridged in the fourth layer (no supports).
- **Both sides of the coupling:** the openBolle mark (the round figure with two feet and a wink), 12 mm tall, upright when the device sits on it. It stays clear of the spring chamber and the slot (at least 2.9 mm of wall behind it).

Lines and the ribs between them are at least 0.6 mm wide for a 0.4 mm nozzle; on the coupling the eye and the smile sit 0.65 mm apart. Turn on elephant-foot compensation in your slicer (about 0.1–0.15 mm) so the small openings in the first layer stay open.

![underside of the carrier](carrier-underside.png)
![side of the coupling](coupling-side.png)

The renders shade the logo darker so you can see it; the print is one colour.

## Files

| file | what |
|---|---|
| `openbolle-coupling-click-test.3mf` / `.stl` | **print this first:** three short couplings with leaf springs of 1.0 / 1.2 / 1.4 mm (number on the side) |
| `openbolle-coupling.3mf` / `.stl` | the coupling, standing on its front face (1.2 mm springs), with the openBolle mark on both sides |
| `openbolle-carrier.3mf` / `.stl` | the carrier, flat on the tape side, with the logo recessed in the underside |

## Print

1. **Click test first.** Press the device onto each test piece and pull it off. Pick the thickest spring that still comes off comfortably with one hand. The coupling file uses 1.2 mm; if another one feels better, ask on [openbolle.nl](https://openbolle.nl).
2. **PETG or ASA, not PLA.** A dashboard in the sun reaches 70–90 °C; PLA softens around 55 °C and the springs lose their tension. ASA lasts longest, PETG is easiest.
3. 0.2 mm layers, 3–4 walls, no supports. Keep the supplied orientation. No brim on the coupling unless your printer struggles with small footprints (then a 3 mm brim on the coupling only).

## Stick

- Thin conforming 3M VHB, about 1.1 mm thick (such as 5952), cut to a 50 mm circle. Ready-made 50 mm round pads are hard to find in Europe. A [10 × 25 cm sheet of 3M VHB](https://www.amazon.de/dp/B0CSJ8LP98) gives you ten circles: draw around the carrier and cut with scissors. Thin dashcam pads made for glass are not a good substitute; they don't follow a textured dashboard.
- Clean the dashboard with isopropyl alcohol. Many dashboards are polyolefin (TPO); VHB only holds well there with primer (3M Primer 94). Press for 30 s and wait 24 hours before putting the device on.
- VHB is rated for long-term use up to about 93 °C. A dark dashboard in full summer sun can get hotter.

## Good to know

- With the coupling, the device sits 16.7 mm higher than directly on the Tesla mount.
- When braking, only the nubs keep the device from sliding out of the open end of the slot. Check with the click test that the device resists a firm push along the slot, also when warm.
- If it rattles, stick a strip of thin felt on top of the coupling. If the click is too heavy, use the thinner spring.

Design © 2026 TriplePlay Labs · [openbolle.nl](https://openbolle.nl) · CC BY-SA 4.0 ([licence](../../../case/v1/LICENSE))
