# openBolle case v2

The same round case as [v1](../older/v1/), with a softer outside and a better closure. It fits the same parts.

> [!IMPORTANT]
> **This design has not been test-printed yet.** The fit was checked in the 3D model only. If you print it, start with the click test and the two shells, and check the seam before you put the electronics in.

![the inside of the front shell and the rear shell](images/shells.png)

## What changed since v1

- **Rounded edges** on the outside: the seam between the shells, the screen opening, the speaker, USB-C and button openings, and the microphone holes.
- **Smoother front and back:** the thin sloped edge next to the print bed is gone. It sagged and left a rough ring.
- **New closure at the top:** eight small bumps on the front shell click behind the inner edge of the rear shell. The two screws at the bottom stay.
- **More room for the speaker** next to the battery guides.

## Files

Pick the battery you have. Only the rear shell differs.

| plate | battery 802842 (8 × 28 × 42 mm) | battery 803040 (8 × 30 × 40 mm) |
|---|---|---|
| click test: piece of rear wall and the antenna holder | [3MF](plates/openbolle-case-v2-accu-802842-click-test.3mf) | [3MF](plates/openbolle-case-v2-accu-803040-click-test.3mf) |
| front and rear shell | [3MF](plates/openbolle-case-v2-accu-802842-shells.3mf) | [3MF](plates/openbolle-case-v2-accu-803040-shells.3mf) |
| everything on one plate | [3MF](plates/openbolle-case-v2-accu-802842.3mf) | [3MF](plates/openbolle-case-v2-accu-803040.3mf) |

For both batteries: [board holder and power button](plates/openbolle-case-v2-board-holder.3mf), and [antenna holder and spacers](plates/openbolle-case-v2-small-parts.3mf). The individual parts are in [stl/](stl/), already in print orientation.

## Printing

1. Print the **click test** and try your battery and antenna.
2. Print the **shells**.
3. Print the **board holder** and the **small parts** on their own plates. On a full plate their thin edges can come loose.

The files are bare: no printer, process or filament settings. They are laid out for a 256 × 256 mm bed.

| setting for the shells | value |
|---|---|
| layer height | 0.12 mm |
| supports | off |
| elephant-foot compensation | **0** (the rounded edge already allows for it) |
| outer wall speed | 60 mm/s or slower |
| material | matt PLA hides the layer lines best; ASA or PETG if the device stays in a hot car |

## Checking the fit

Line up the screw holes and press the edge together evenly. The seam should close all around and the top should stay closed when you pull lightly. Stop if it takes a lot of force or if you see white stress marks. Do not use the screws to pull the seam shut.

## Parts and assembly

The same as v1: see [parts to buy](../older/v1/README.md#parts-to-buy), [screws](../older/v1/README.md#screws) and [assembly](../older/v1/README.md#assembly). **Check the battery polarity first**; it is explained there.

## Licence

Design © 2026 TriplePlay Labs · [openbolle.nl](https://openbolle.nl) · CC BY-SA 4.0 ([licence](LICENSE))
