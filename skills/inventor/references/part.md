# Parts, sketches and drawings

## Sketches and features

- Fully define every sketch and feature you create or modify: size, location and intended fit.
- Call `PlanarSketch.Solve()` after setting constraints or parameter expressions and before reading `ConstraintStatus`.
- For cuts in multi-solid parts, set `AffectedBodies` explicitly and verify the resulting B-Rep on those bodies.
- Use named parameters for values the user is expected to edit.
- Set or verify the document mass display unit (kg).
- Preserve imported geometry and state the limits on feature-level editing.

## Printed and cut parts

- Consider printer build size, print orientation against the load direction, supports, splitting and reassembly, heat-set insert bores, and surfaces that touch moving material. State assumed material and infill.
- Leave room for tools, soldering, plugs and wire routes from the start, and allow the device to be removed for service.
- When adding vents, lightening holes or wire slots to a loaded part, compare before and after, including joints and corners (see `inspect.md`).

## Drawings

- When a drawing is requested, include the dimensions, units and specified tolerances needed to make or inspect the part.
- Trace critical dimensions to a specification or measurement, and mark estimated or missing values.
