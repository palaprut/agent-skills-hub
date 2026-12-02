# Manual Inventor review

Use this reference for user-requested design review. Select the sections relevant to the request and use Inventor’s inspection tools as needed. The user decides which findings to fix.

## By deliverable

- **Parts:** dimensions, sketches fully constrained, features fully dimensioned, feature health, solid bodies.
- **Assemblies:** placements, native constraints on every affected placement, constraint health with no conflicting or redundant constraints, degrees of freedom, travel and clearance through the whole motion.
- **Hardware:** every affected screw and insert is coaxial with its hole, fully seated, correctly oriented, counted against the mounting points, and clear of other parts.
- **Mounts:** collisions, wire passages, tool access and service removal.
- **Drawings:** affected views, dimensions and sheets.
- **Exports and output files:** each requested file exists, is not empty and was written by this task, and nothing else in the output folders changed unexpectedly. Inspect views when appearance or visual fit matters.
- **Units:** mass in kg.

## Interference

- Use `AnalyzeInterference`. Per-body TransientBRep intersection against occurrence proxies has reported false "no contact".
- Mesh models without solids are ignored by interference analysis. Check them another way (for example by sampling the mesh) and say so.
- A clean CAD result does not prove physical fit. List dimensions taken from estimates, photos or reference models.

## Strength

- State the method, assumptions and limits. Say strength is unchanged only when the result supports it; section properties alone are not an FEA.

## Handoff

Report measured findings and any inspection limits. Leave design changes to the user unless they request an edit.
