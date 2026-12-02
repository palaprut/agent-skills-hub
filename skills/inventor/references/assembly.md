# Assemblies

## Constraints

- Locate every component you place or change with native, editable constraints (Mate, Flush, Insert, Angle). Use occurrence transforms only for initial positioning.
- Ground a base occurrence where appropriate. Use durable reference geometry and keep the intended freedom of moving parts.
- Resolve occurrences, geometry, coordinate frames and intended motion first. Calculate transforms, test one representative placement, then apply the rest in small verified batches and save after a coherent batch.
- A healthy constraint can still fail to hold or locate a part. Verify the part's actual position.
- After resizing a part or moving holes, find components constrained to that part's origin planes with offsets, update the offsets, and verify each is coaxial with its new hole.

## Hardware

- When adding or changing a mounting point, include all of its screws, heat-set inserts and slot nuts, using the same files and types as comparable joints in the assembly. Ask when size or length is unclear.
- For many identical points, do one first; show it to the user when the hardware choice is not already settled.
- File new hardware into browser folders following the assembly's existing pattern.

## Variants and copies

- A saved-as copy of an assembly shares referenced files, and adaptivity is shared state. Changing a flag in the copy can change the original, and updating can fail with "Adaptive component incorrectly being driven by more than one parent".
- Fork all adaptive parts, including nested ones, before touching any flag. Fork subassemblies with Inventor SaveAs, because a plain file copy can break relative references.
- After each step, check that no original document is dirty. In-memory adaptive flags of the original can still change without it becoming dirty, so check them too before any later save of the original.
