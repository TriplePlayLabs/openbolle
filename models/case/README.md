# openBolle case

The printed case for the openBolle device: a round shell in two parts around the Waveshare ESP32-S3-Touch-AMOLED-1.75 board, with room for the GPS antenna, the speaker, a battery and a USB-C socket in the back.

Everything here belongs together: one design, always the newest (December 2026).

> [!IMPORTANT]
> **This design has not been test-printed yet.** The fit was checked in the 3D model only. If you print it, start with the click test and the two shells, and check the seam before you put the electronics in.

![the inside of the front shell and the rear shell](images/shells.png)

## Files

Pick the battery you have. Only the rear shell differs.

| plate | battery 802842 (8 × 28 × 42 mm) | battery 803040 (8 × 30 × 40 mm) |
|---|---|---|
| click test: piece of rear wall and the antenna holder | [3MF](plates/openbolle-case-accu-802842-click-test.3mf) | [3MF](plates/openbolle-case-accu-803040-click-test.3mf) |
| front and rear shell | [3MF](plates/openbolle-case-accu-802842-shells.3mf) | [3MF](plates/openbolle-case-accu-803040-shells.3mf) |
| everything on one plate | [3MF](plates/openbolle-case-accu-802842.3mf) | [3MF](plates/openbolle-case-accu-803040.3mf) |

For both batteries: [board holder and power button](plates/openbolle-case-board-holder.3mf), and [antenna holder and spacers](plates/openbolle-case-small-parts.3mf). The individual parts are in [stl/](stl/), already in print orientation.

## Click test

The click test is a small piece of the rear wall with the battery clips and the speaker tabs, plus the GPS antenna holder. Print it for your battery (0.2 mm layers, PLA, any colour).

- **Battery:** slide it into the piece of rear wall. It should click past the four small nubs, sit firmly and come out again when you push a side guide aside with a fingernail.
- **GPS antenna:** lay it in the holder, ceramic side down towards the frame and the edge where the cable comes out at the bottom. Slide the right side under the fixed hook, then press the left side down until the spring arm clicks. It should lie flat without being squeezed. To take it out, push the spring arm outwards and lift the left side.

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

## Parts to buy

Everything you need for one openBolle device. No programming or soldering: everything uses small plugs and small screws. The full build guide (in Dutch) is at [openbolle.nl/docs/bolle/zelf-bouwen](https://openbolle.nl/docs/bolle/zelf-bouwen).

| part | details | buy |
|---|---|---|
| **Board** | Waveshare **ESP32-S3-Touch-AMOLED-1.75**, the version **with GPS** (the box says -G). A round screen with two microphones and connectors for a speaker and a battery. | [AliExpress (GPS version)](https://nl.aliexpress.com/item/1005009067973350.html) · [Amazon (complete set)](https://www.amazon.nl/dp/B0F7XWWMJW) · [Waveshare manual](https://docs.waveshare.com/ESP32-S3-Touch-AMOLED-1.75) |
| **GPS antenna** | A flat 27 × 27 mm square with a small plug. Comes with the GPS version. Without the antenna the device cannot find where it is. | included with the board |
| **Speaker** | Waveshare 8 Ω 2 W, type B: 30 × 20 × 6.8 mm, with a 2-pin 1.25 mm plug. | [Waveshare](https://www.waveshare.com/product/displays/accessories/speakers/8ohm-2w-speaker-b.htm) |
| **Battery** | A flat 3.7 V LiPo with a 2-pin 1.25 mm plug, size **802842** (8 × 28 × 42 mm) or **803040** (8 × 30 × 40 mm, about 1000 mAh). Print the rear shell that matches. | [Amazon (803040)](https://www.amazon.nl/dp/B0DPZNZ4D6) |
| **USB-C cable** | A short cable from USB-C to a USB-C socket with a screw-on plate (20 mm wide, holes 16 mm apart). This is how you charge the device from the back. | [AliExpress](https://nl.aliexpress.com/item/1005009100645444.html) |
| **Screws** | All 2 × 8 mm, stainless steel: 7 self-tapping screws for the plastic and 3 ordinary M2 screws for the board. See [Screws](#screws) below. | [KING Microschroeven](https://www.kingmicroschroeven.nl/plaatschroef-voor-kunststof-2-x-8-mm-rvs-50-stuks.html) |
| **Filament** | PLA for indoor use. ASA or PETG if the device stays in the car, because they handle heat better. | |
| Phone (optional) | An iPhone for messages, calls and music | |

> [!CAUTION]
> **Check the battery polarity.** Before you connect a battery, **check which wire is plus**. The red wire is plus. Compare it with the **+** at the battery connector on the board. Many cheap batteries have the plug the other way round. Connect it the wrong way and the board breaks.
>
> In shops the plug is called MX1.25, PH1.25 or Micro JST 1.25. It is 2 pins at 1.25 mm pitch.

The speaker has the same plug. For a speaker it does not matter which way round it goes in.

### Screws

Stainless steel screws from KING Microschroeven (Netherlands). They come in packs of 50, so one pack is enough for several devices.

| screw | per device | where it goes | article no. | product page |
|---|---|---|---|---|
| Self-tapping screw for plastic, 2 × 8 mm, stainless steel (pack of 50) | 7 | 2 close the case from the outside at the bottom, 3 fix the board holder into the screw holes of the front shell, 2 hold the USB-C socket plate from the inside, each with a printed spacer under the head | A370-020-008 | [kingmicroschroeven.nl](https://www.kingmicroschroeven.nl/plaatschroef-voor-kunststof-2-x-8-mm-rvs-50-stuks.html) |
| Machine screw M2 × 8 mm, hex socket, stainless steel (not self-tapping) | 3 | through the board holder and the GPS antenna holder into the metal standoffs of the board | | |

Every screw is 2 × 8 mm. The three screws that go into the board are ordinary M2 machine screws, because they go into metal. Everything that goes into the plastic uses self-tapping screws. No washers and no other screw lengths are needed. The two printed spacers at the USB-C plate are needed, though: without them the 8 mm screws would come through the back of the case.

## Assembly

1. Screw the USB-C socket plate into the rear shell from the inside with two self-tapping 2 × 8 mm screws, each through a printed spacer: screw, spacer, plate.
2. Put the speaker in and lead its wire through the cut-out in the left battery guide. Slide the battery in upright, wire at the top, until it clicks past the four nubs.
3. Put the board on the board holder with the GPS antenna holder on top, and fix them with the three M2 × 8 mm machine screws into the board's metal standoffs.
4. Plug the antenna into the board first, cable turned towards the bottom edge, and lead the cable up through the slot. Then click the antenna into its holder as in the click test.
5. Plug in the angled connector, fold the ribbon cable and close the shells.

The step-by-step guide with photos is in the build guide (in Dutch): [openbolle.nl/docs/bolle/zelf-bouwen](https://openbolle.nl/docs/bolle/zelf-bouwen#in-elkaar-zetten).

## Printed one before?

Print both shells again. The closure changed in December 2026, so a new shell does not fit an older one. The board holder, power button, spacers and antenna holder stayed the same.

## Licence

Design © 2026 TriplePlay Labs · [openbolle.nl](https://openbolle.nl) · CC BY-SA 4.0 ([licence](LICENSE))
