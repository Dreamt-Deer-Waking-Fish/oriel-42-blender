# Assessment | Refit an asymmetric listening fixture

Provide the participant with a working copy of Oriel.blend and this page. Keep the original, reference folder, verifier and solution search with the reviewer. The file already contains the product. This assignment tests control discovery, measurement and preservation of editability.

## Brief

A listening fixture has different mounting stations on its two sides. Adjust the left and right suspensions independently to match the world coordinates below. Save a new, editable file named Fitted.blend. State the six integer readings and maximum absolute coordinate error in millimetres.

In the Outliner select **00  |  Fit controls**, then Object Properties > Custom Properties. L denotes the wearer's left, which lies on +X. The front of the product faces -Y. Measure in millimetres. The scene uses one metre per Blender unit.

| Reading on each side | Permitted integers | Meaning |
| --- | ---: | --- |
| rail | 0 to 8 | Lower the carriage by 2 mm per index |
| toe | −10 to 10 | Spin about the slide's Z axis in degrees. Positive is mirrored between the two ears. |
| cant | −4 to 12 | Tilt about the swivel's local Y axis in degrees. Positive moves the lower rim inwards. |

## Fiducials

Read the **evaluated meshes** after the modifiers. The flat ends are the two large polygonal end faces of each turned part. The centre means the mean of the end polygon's vertices in world space.

- **Disc** is the centre of the Medallion end face furthest from the head, beneath the printed name.
- **Screen** is the centre of the Ear screen end face facing the head, beneath the fabric letter.
- **Axis** is the midpoint between A Pivot and B Pivot. Find each pin's centre halfway between its two flat ends.

| Side | Fiducial | X mm | Y mm | Z mm |
| --- | --- | ---: | ---: | ---: |
| L | Disc | 123.4130 | −1.1746 | −17.9574 |
| L | Screen | 90.5163 | 0.5494 | −12.1489 |
| L | Axis | 101.0000 | 0.0000 | −14.0000 |
| R | Disc | −123.5545 | 3.1698 | −6.7954 |
| R | Screen | −90.4502 | −1.4827 | −5.6280 |
| R | Axis | −101.0000 | 0.0000 | −6.0000 |

## Acceptance

1. Save a copy and reopen it with automatic script execution disabled. Keep the original unit scale. All 18 coordinates must pass individually with absolute error at most **0.07 mm**.
2. Change only the six integer custom properties. Preserve object and data names, assembly hierarchy, offsets, authored geometry, material slots, lighting, cameras and native modifiers. Leave all parts visible and all six drivers responsive. Do not use an animation, mesh substitution, detached marker or background script.
3. The reviewer will test both asymmetric end stops and 12 one-axis excursions, then restore the submitted readings. The marker centres must continue to follow the mechanism. The automated check is accompanied by inspection of construction and appearance.
4. Provide a short note on how the fit was achieved. Report a failed dimension if any axis misses. Do not round an out-of-tolerance reading into a pass.

Start with the hinge height. The disc and screen centres lie on opposite sides of it. Their line gives the ear orientation. The two halves can be solved separately.
