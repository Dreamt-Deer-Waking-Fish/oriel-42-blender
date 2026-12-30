# ORIEL 42

[中文使用说明](README.zh-CN.md) · [Assignment](TASK.md) · [Reviewer sheet](reference/SOLUTION.md) · [Provenance and rights](ORIGIN.md)

![ORIEL 42 front three-quarter view](preview/01-portrait.png)

An editable Blender product study and a fitting problem in the same file. A brushed yoke carries a spruce-green housing around an annular cushion. Each grille uses one curved blade repeated around the badge. The channel marks on the headband have different raised bars so the two sides remain distinguishable without colour.

The design lets a reviewer test whether someone can reach an asymmetric alignment while preserving a live mechanism. The two shells, pads, posts and badges remain separate, even after saving a new pose. The subject is a fictional listening product. No real audio performance or ergonomic measurement is asserted.

## First use

1. Extract the complete archive and open **Oriel.blend** in Blender 4.5 LTS. The reference was saved and checked in Blender 4.5.18 on Windows ARM64. Leave automatic script execution off. The product needs no network, plug-ins, installed fonts, textures or supporting project files.
2. The starting camera frames both ears. Press F12 for the Cycles appearance. Solid viewport colours are an editing aid. Use the cameras in collection 10 for the remaining four views.
3. Select **00  |  Fit controls** in the Outliner. In Object Properties > Custom Properties, move **L rail** from 4 to 5. The left pair of steel runners and the entire ear move down 2 mm. The guide stays still. The right pivot stays at Z = −8 mm. Reset L rail to 4.
4. Vary **L toe** to rotate the yoke and **L cant** to tilt the shell inside it. The cushion, screen and connector follow the shell. The hinge pins stay with the yoke. All six settings start at 4, 5 and 6 per ear for rail, toe and cant. Save experiments under a new name.

## Where the assembly lives

| Collection | Editable contents |
| --- | --- |
| 00 and 01 | Control object, six native simple-expression drivers, attachment frames, crown layers, pad and stitch paths |
| 02 and 03, L / R | Fixed receiver with a through slot, moving twin rails, index marks, swivel races, yokes and two pivot ends per ear |
| 04 and 05, L / R | Sculpted soft cushion with an actual opening, printed screen, internal driver study, rear baffle, shell and enamel |
| 06 and 07, L / R | Copper and nickel lip, array of 84 curved blades, editable badge lettering, jack with 38 grip ribs, secondary vent seats |
| 08 to 10 | Curved paper sweep, rectangular area lights and five camera views |

The file has a transform hierarchy and native drivers. It contains no armature, keyframed action, simulation, Geometry Nodes, baked cache or executable text. The one embedded note is plain text. The loose stock and array sources remain editable. Internal parts illustrate the assembly. Their tolerances have no manufacturing or acoustic significance.

## Review

Use [TASK.md](TASK.md) with a copy of the source. Keep [the measurements](reference/measurements.json), [solution](reference/SOLUTION.md) and verify folder with the reviewer. The standalone search uses Python 3.11 and its standard library. The mesh checker runs inside Blender itself. Run these from the extracted root, substituting the executable path when needed.

    blender --background --factory-startup --disable-autoexec Oriel.blend --python-exit-code 2 --python verify/inspect_fit.py -- source
    python -B verify/search_pose.py
    blender --background --factory-startup --disable-autoexec Fitted.blend --python-exit-code 2 --python verify/inspect_fit.py -- answer

The first run must exit 0 and emit **ORIEL PASS** once with check = source and sweep = 14. The search prints **UNIQUE**, with 3,213 settings examined for each side. The third command applies only after you save a fitted copy. It must exit 0 with check = answer. Use **measure** instead of **answer** to inspect a working pose. The verifier restores controls in memory and never saves the file. Keep trusted scripts separate from participant files. The scripts are functional checks and provide no execution isolation.

## Product views

[Portrait](preview/01-portrait.png) · [Opposite shoulder](preview/02-suspension.png) · [Iris grille](preview/03-iris.png) · [Guide and slide](preview/04-guide.png) · [Pad and screen](preview/05-liner.png)

The five PNGs are direct Cycles renders of the saved scene at 1600 × 1280. Preview copies use a fixed seed with denoising and a 16-sample ceiling on view 01, 12 on the others. The editable file is configured for 1920 × 1536, 80 samples and adaptive sampling for subsequent rendering. Hardware and sample settings can affect the final pixels. Check original bytes with [SHA256SUMS](SHA256SUMS).
