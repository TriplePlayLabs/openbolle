# openBolle case v1

The printed case for the openBolle device: a round shell in two parts around the Waveshare ESP32-S3-Touch-AMOLED-1.75 board, with room for the GPS antenna, the speaker, a battery and a USB-C socket in the back. The GPS antenna lies flat in its own holder, as far from the battery as the layout allows.

| folder | what |
|---|---|
| [plates/](plates/) | ready-made 3MF print plates |
| [stl/](stl/) | the individual parts as STL files, already in print orientation |
| [images/](images/) | top views of the plates, the two rear shells and the back of the rear shell |

The same files are also attached to each [release](https://github.com/TriplePlayLabs/openbolle/releases): the 3MF plates and `openbolle-case-v1-stl.zip`.

## Choose your battery

Two flat 8 mm LiPo batteries are common. Only the rear shell differs; every other part is the same. Pick the files that match your battery.

| battery | size (thick × wide × long) | everything on one plate | click test |
|---|---|---|---|
| **802842** (narrow) | 8 × 28 × 42 mm | [`openbolle-case-v1-accu-802842.3mf`](plates/openbolle-case-v1-accu-802842.3mf) | [`openbolle-case-v1-accu-802842-click-test.3mf`](plates/openbolle-case-v1-accu-802842-click-test.3mf) |
| **803040** (wide) | 8 × 30 × 40 mm | [`openbolle-case-v1-accu-803040.3mf`](plates/openbolle-case-v1-accu-803040.3mf) | [`openbolle-case-v1-accu-803040-click-test.3mf`](plates/openbolle-case-v1-accu-803040-click-test.3mf) |

![the two rear shells: the battery bay for 802842 (top) and 803040 (bottom)](images/rear-shells-802842-803040.png)

## Logo on the back

The back of the rear shell carries the openBolle mark (the round figure with two feet and a wink), 14 mm tall and recessed 0.6 mm, below the two speaker openings. It sits on the print bed, so the first three layers print it; the recess is bridged in the fourth layer, no supports. Its lines and the ribs between them are at least 0.6 mm wide for a 0.4 mm nozzle. The click test carries the same mark, so you can check how it prints. Turn on elephant-foot compensation in your slicer (about 0.1–0.15 mm) so the small openings in the first layer stay open.

![the back of the rear shell with the openBolle mark](images/rear-shell-back.png)

The render shades the logo darker so you can see it; the print is one colour.

## Print the click test first

The click test is a small piece of the rear wall with the battery clips and the speaker tabs, plus the GPS antenna holder. Print it for your battery (0.2 mm layers, PLA, any colour).

- **Battery:** slide it into the piece of rear wall. It should click past the four small nubs, sit firmly and come out again when you push a side guide aside with a fingernail.
- **GPS antenna:** lay it in the holder, ceramic side down towards the frame and the edge where the cable comes out at the bottom. Slide the right side under the fixed hook, then press the left side down until the spring arm clicks. It should lie flat without being squeezed. To take it out, push the spring arm outwards and lift the left side.

If both fit, print the case.

## Printing

- Made and tested on a **Bambu Lab X2D** (256 × 256 mm bed). Other printers with the same bed size work too.
- The 3MF files are bare: no printer, process or filament settings. Choose your own profiles in the slicer. Every part starts right of x = 21 mm.
- Two colours: **black** for the front shell, board holder, button, antenna holder and spacers, **orange** (or your own colour) for the rear shell. When you open a file, Bambu Studio asks how to map the two colours to your filaments. That is normal.
- The plate with everything is full. On a full plate the thin edges of the board holder and the spacers can come loose. If that happens, print the separate plates below instead.
- No supports needed.

| plate | what |
|---|---|
| `openbolle-case-v1-accu-<battery>.3mf` | all parts of one case on one plate |
| `openbolle-case-v1-accu-<battery>-click-test.3mf` | the click test (print first) |
| `openbolle-case-v1-accu-<battery>-shells-two-colour.3mf` | front shell (black) and rear shell (colour) |
| `openbolle-case-v1-accu-<battery>-shells-one-colour.3mf` | the same two shells, one colour |
| [`openbolle-case-v1-board-holder.3mf`](plates/openbolle-case-v1-board-holder.3mf) | board holder with snap-off brim, and the power button |
| [`openbolle-case-v1-small-parts.3mf`](plates/openbolle-case-v1-small-parts.3mf) | GPS antenna holder and three spacers (2 needed, 1 spare) |

Replace `<battery>` with `802842` or `803040`.

**After printing:** break off the brim around the small spring arm of the board holder (at the tabs) so the arm springs freely, and break the brim off the spacers. Check that the spring arm of the antenna holder moves freely.

## Printed parts

![all parts on one plate, battery 802842](images/plate-accu-802842.png)

| file | part | colour | count | what it does |
|---|---|---|---|---|
| [`1_front-shell.stl`](stl/1_front-shell.stl) | front shell | black | 1 | goes around the screen |
| [`2_rear-shell-802842.stl`](stl/2_rear-shell-802842.stl) or [`2_rear-shell-803040.stl`](stl/2_rear-shell-803040.stl) | rear shell | colour | 1 | holds the speaker, the battery and the USB-C socket, with the logo |
| [`3_board-holder.stl`](stl/3_board-holder.stl) | board holder | black | 1 | the board is screwed onto it |
| [`4_power-button.stl`](stl/4_power-button.stl) | power button | black | 1 | a cap over the board's power button |
| [`5_spacer.stl`](stl/5_spacer.stl) | spacer | black | 2 (3 on the plate, 1 spare) | 2 mm ring under the head of each USB-C plate screw, printed with a snap-off brim |
| [`6_gps-antenna-holder.stl`](stl/6_gps-antenna-holder.stl) | GPS antenna holder | black | 1 | sits on the board under the board screws; the antenna clicks into it |
| [`click-test-rear-wall-802842.stl`](stl/click-test-rear-wall-802842.stl) / [`click-test-rear-wall-803040.stl`](stl/click-test-rear-wall-803040.stl) | click test | any | 1 | piece of rear wall with the battery clips |

The labels in the plate pictures use the internal part names; the numbers match the files above.

![all parts on one plate, battery 803040](images/plate-accu-803040.png)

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

## Licence

Design © 2026 TriplePlay Labs · [openbolle.nl](https://openbolle.nl) · CC BY-SA 4.0 ([licence](LICENSE))
