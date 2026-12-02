---
name: mech-cad
description: "Workflow for mechanical CAD work in any 3D or 2D program: parts, assemblies, drawings, DXF/STEP/STL/3MF and fabrication files. Use for any task that creates, edits, checks or exports mechanical CAD, then also load the program's adapter skill."
---

# Mechanical CAD workflow

Project instructions override this skill. This skill says what to do at each stage; the adapter skill says how to do it in a specific program.

## Program adapters

| Program or files | Adapter |
|---|---|
| Autodesk Inventor (`.ipt`, `.iam`, `.idw`, Inventor `.dwg`) | `inventor` skill |
| STL/3MF print files (any CAD source) | `fdm-print` skill |
| Any other program, or DXF files edited by script | No adapter yet. Read [references/adapters.md](references/adapters.md) before automating. |

## Who does what

- **Main chat** (or an agent the user chose as main): takes the request, asks the user, does the work itself by default, and owns the result.
- **Subagent**: only when the user asks for or permits one, for a bounded long job or an independent review. It does the work itself, does not delegate further, and returns questions to its requester instead of guessing.
- **Design review** is led by the user. Invoke `cad-reviewer` only when the user explicitly requests that agent. Keep CAD QA scripts and Git or agent QA hooks out of the workflow.
- **One writer** per program instance and file set at a time. While another session or subagent may be writing, do not write, save or run another script against the same program.

## Stages

1. **Intake.** Establish target files (original, variant or both), dimensions and units, placement, fit and tolerances, loads, motion, process and material, outputs, and what must stay untouched. If a required input is missing, ambiguous or conflicts with a reference, ask and wait. Assume design values only when the user delegates the decision.
2. **Survey (read-only).** Program and version, target files, references, unsaved work, existing errors and interference. Use these observations to distinguish existing conditions from changes when needed.
3. **Plan.** Reference scheme and named parameters, mounting and hardware, wire, tool and service access, motion range, manufacturing method, and how to inspect the requested changes. Put real design choices to the user before building.
4. **Build or edit.** A redesign of an existing part goes into a copy unless the user says otherwise. Back up before risky edits without saving anyone's unsaved work. Work in small batches you can verify, test one representative placement before repeating it, and save with the adapter's safe method.
5. **User review.** The user can inspect the saved design using the [manual review checklist](references/qa-checklist.md) and decide what to fix.
6. **Handoff.** Report changed files, save state, assumptions, and any observations relevant to the user’s review.
7. **Fabrication output** (only when requested). Export, then check the actual files, not the model.

New design versus edit: a new design starts from a reference scheme and parameters; an edit starts by finding everything that references the changed geometry (holes, constraints, mates, offsets, copies, variants).

## New lessons

When a verified behavior would help future work and is not covered, tell the user, propose the exact rule, and add it only after they approve: program-specific rules go in the adapter, general rules here, and project facts in the project's own notes.
