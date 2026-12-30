# Reviewer sheet | Asymmetric fixture

## Fit and confirmation

| Side | rail | toe ° | cant ° |
| --- | ---: | ---: | ---: |
| L | 7 | −3 | 10 |
| R | 3 | 8 | 2 |

The saved source starts at 4, 5 and 6 on each side. It deliberately misses the target. Change the six integers on **00  |  Fit controls** and save a copy as Fitted.blend. Keep the original for repeat trials.

The hinge gives the rail index directly. Its Z coordinate is −2 times the rail index in mm. The vector from the inner screen to the outer end of the medallion is 33.45 mm long. The outward unit direction of that vector is denoted by n. Cant is the negative inverse sine of n.z. Toe can be recovered by atan2(n.y, abs(n.x)). Convert both angles to degrees and select the closest allowed integer values.

For a separate check, run the supplied discrete search with a standard Python 3.11 installation from the package root.

    python -B verify/search_pose.py

The script rotates axial offsets in local coordinates and maps them into the wearer frame. It considers 9 × 21 × 17 = 3,213 candidates per side. The largest absolute coordinate errors for the next closest settings are 0.3909982 mm on L and 0.3931697 mm on R. The 0.07 mm tolerance leaves one solution per side. The left and right target constraints are independent. The unique pair follows from the two unique side solutions.

## Reopening the saved file

    blender --background --factory-startup --disable-autoexec Fitted.blend --python-exit-code 2 --python verify/inspect_fit.py -- answer

Use the verifier from a trusted copy. The evaluated mesh readings recorded on reopening the test answer are in [measurements.json](measurements.json). The largest measured coordinate error is below 0.001 mm for this digital reference. These are computed positions of geometric features only.

A successful run returns 0, prints ORIEL PASS once and reports check = answer, six drivers, six shape checks and a sweep of 14. Both driver directions and preservation matter. Missing success markers, disabled axes, a failed code, error output or a saved source presented as the answer fail the check. For a negative control change one rail by a single index. That side's axis Z will miss by 2 mm.

## Scope of the verifier

The native checker reads the cap vertices after evaluation, checks dedicated features of both pads and shells, examines the parents, arrays and drivers, samples the motion and restores the incoming controls in memory. A separate review should check fine material, lighting and styling changes side by side with the five supplied views. It does not try to detect every possible Blender edit or sandbox an untrusted scene. Evaluate unfamiliar files in an isolated offline workspace. Use fresh copies of the reference file and checker.
