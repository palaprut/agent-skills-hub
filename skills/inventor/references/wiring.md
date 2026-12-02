# Wiring by script

- Draw each wire as 3D-sketch lines with auto-bend and sweep it as a new solid body (a Join merges wires with connectors).
- Verify `ConstraintStatus` on every 3D line and arc. In Inventor 2027.2 it could not be read from the `Sketch3D` object.
- State assumed port positions, terminal order and plug sizes.
- If wires live in a separate assembly or are generated from fixed coordinates, tell the user they will not follow moved parts.
