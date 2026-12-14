# Potato Ducks · FIRST LEGO League Team #73559

![Design preview showing the mascot on the coin front, the duck footprint on the reverse, and the standalone duck with its engraved stand](docs/design_preview.png)

A 60 mm magnetic coin and freestanding display mascot for FIRST LEGO League Team #73559. The state-event front has a flexing Potato Duck, **POTATO DUCKS** on the top rim, and **TEAM #73559** curved along the bottom. The reverse celebrates the **STATE CHAMPIONSHIP** in **MASON, MI**, with **TEAM #73559**, **BIOGLOW**, a light green BIOGLOW panel with navy lettering and the official vector-derived leaf and circuit emblem, including its split interior and four yellow contacts on a green tile, and **2026–27 FIRST CANOPY**, inspired by the event shirt. The coin uses five colors, adding light leaf green to the original palette; the leaf/circuit geometry comes from the supplied official CMYK PDF. Its two original leaf-green shades share one green filament; fine background texture is omitted at this print size. [FIRST’s official season page](https://www.firstinspires.org/first-canopy) identifies CANOPY as the biodiversity-themed season and BIOGLOW as the LEGO League challenge. All coin lettering uses one bold font at a shared 4.4 mm nominal size and stroke weight. The stand retains its yellow-filled **#73559**.

## Download a versioned print pack

Open [GitHub Releases](../../releases) for a ZIP containing the coin and mascot projects, model exports, and assembly instructions from that version. Changes to the main branch go through pull requests. After a merge, GitHub Actions checks the package and publishes a new versioned ZIP.

## Which file should I open?

| To print | Open in Bambu Studio | What's included |
| --- | --- | --- |
| Coin or fridge magnets | [Coin project](print/coin/Potato_Ducks_H2C_5color_CONFIGURED.3mf) | Both faces, each with one center magnet pocket |
| Standalone mascot | [Mascot and stand project](print/mascot/Potato_Duck_Mascot_H2C_4color.3mf) | Flat-backed duck and separate engraved stand |

Open the coin and mascot files **as projects** to keep the Bambu Lab H2C settings and color assignments. The coin uses five PLA colors: **navy, brown, yellow, orange, and light green**. The mascot still uses the original four colors. Match the project colors to your loaded AMS spools and check the sliced preview before printing.

## Print the magnetic coin

1. Print both faces artwork up. Each face has one centered **Ø15.30 × 2.05 mm** pocket for a **Ø15 × 2 mm** disc magnet.
2. Dry-fit the magnets and mark their orientation so the faces attract back-to-back. Glue one magnet into each pocket with adhesive suitable for PLA and the magnet coating. Keep the magnets flush or just below the surface and let the glue cure fully.
3. Snap the halves together and rotate them by hand, or pull them apart to use them as fridge magnets. The coin halves themselves stay unglued.

The rim is **3.60 mm** thick per face, or **7.20 mm** assembled; the raised artwork adds **0.40 mm** per face. Test magnet fit and holding strength before batching.

## Print and assemble the mascot

Print the duck flat with the artwork facing up and the stand with its slot facing up. Once the parts have cooled, slide the plain tab into the beveled slot opening. Face the duck toward the engraved **#73559** so the team number is visible. Dry-fit the tab before using any adhesive.

## Browse the files

| Folder | Contents |
| --- | --- |
| [`print/`](print/) | Configured H2C projects for the coin, mascot and stand |
| [`models/3mf/`](models/3mf/) | Generic multipart 3MF exports for other printer setups |
| [`models/stl/`](models/stl/) | Color-separated STLs, monochrome alternatives |
| [`sources/`](sources/) | Editable model generator and coin artwork |
| [`docs/`](docs/) | Design preview |
| [`validation/`](validation/) | Geometry and Bambu Studio slicing reports |

For the color-separated STLs, import all parts for a given model together as one multipart object so they stay aligned. Assign each part a filament using the color in its filename. Use the same yellow spool for yellow and yellow-accent parts, and the same navy spool for navy and navy-detail parts. There is no separate gold or black filament. The fused monochrome STLs preserve the body and magnet pocket. Use the multipart models for the raised artwork and yellow stand number.

## Validation and rebuilding

The configured coin and mascot projects were sliced in Bambu Studio with a 0.4 mm nozzle and 0.20 mm layers. The coin uses Arachne variable-width walls for small colored details. Both use a slower top-surface pass for a smoother finish. Coin lettering, duck, footprint and trim rise 0.40 mm above the navy field (two 0.20 mm layers). If navy still tints the lighter colors, check the navy-to-light flushing volumes in your AMS setup. The coin lettering was also checked against the sliced top-layer toolpaths. GitHub also checks that the configured projects match their STL sources and retain the expected PLA assignments (five for the coin, four for the mascot). This does not replace slicer or physical-print checks. The geometry checks and slice results are in [`validation/`](validation/). The centered magnet pocket targets **Ø15 × 2 mm** discs; dry-fit one set before printing a batch. The 15.3 mm pocket roof bridges across the opening; test one face for sagging before batching. Avoid adding permanent ribs inside the pocket, which would obstruct the magnet.

To regenerate the generic models and artwork from the repo root:

```sh
python -m pip install -r sources/requirements.txt
python sources/build_models.py
```

The generator writes the generic exports, preview, and geometry report into the repository layout. The configured H2C coin and mascot projects are saved separately and are not rebuilt by this command.
