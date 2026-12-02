# Manual CAD review checklist

Use this reference to inspect the parts of the design affected by the change. Record findings with measurements or observations when available.

## 1. Intent

- Result matches the request: dimensions, units, positions, counts, target file (original, variant or both).
- Files that had to stay untouched are unchanged.

## 2. Model integrity

- **Sketches and profiles:** fully defined; driving values use named parameters where the user will edit them.
- **Features and bodies:** no errors or warnings; intended number of solid bodies; cuts affect the intended bodies.
- **Assemblies:** every affected component located by the program's native relations (constraints or mates), none failing, conflicting or redundant; fixed parts have no free degrees of freedom; moving parts keep their intended motion.
- **References:** all referenced files resolve; no unintended unsaved files remain.

## 3. Fit and assembly

- No new interference, checked through the full range of motion. Mesh-only models may be skipped by solid interference tools: check them another way and say so.
- **Hardware:** every screw, insert and nut present, coaxial with its hole, fully seated, correct length and orientation, matching comparable joints.
- **Access:** tool reach to every fastener, wire and plug routes with bend room, solder room, and removal for service.
- **Clearances:** stated for moving material (paper, trays, cables) and for parts sized from estimates.

## 4. Structure

- Load path from each load to the frame is continuous and fastened.
- Method, loads, material values, assumptions and limits are stated. Say strength is unchanged only when the result supports it.
- Acceptance criteria (load, safety factor, deflection) come from the user. Without them the result is **not checked**, not a pass.

## 5. Manufacturing (by process)

- **FDM print:** fits the build volume; orientation puts layers so the main load does not split them; overhangs and supports; minimum wall; insert bores per insert spec; holes and fits allow for print tolerance where the user wants it; material and infill stated as assumptions.
- **Laser-cut sheet (acrylic, wood):** stock thickness; closed contours only; minimum web and hole-to-edge distance; kerf handling stated; slots match mating thickness.
- **Sheet metal:** bend radius and relief; flat pattern exists; hole-to-bend distance.
- **Machined:** tool access and internal corner radii; tolerances and surface finish where needed.

## 6. 2D drawings and DXF

- Scale 1:1 and units in the file; views, dimensions, tolerances and notes needed to make or inspect the part.
- DXF: closed contours, no duplicate or zero-length entities, layers separated by operation (cut, engrave, mark), one part per file or clearly labelled.

## 7. Exported files

- Each requested file exists, is not empty, was written by this task, and has the right units and size.
- Nothing else in the output folders changed unexpectedly.
- Open or render the output when appearance or fit matters (thumbnails, slicer plates, part counts).
