---
name: inventor
description: "Autodesk Inventor CAD work on local Windows: inspect, create or edit parts, assemblies and drawings, check fit and motion, export CAD. Use whenever a task reads or changes .ipt, .iam or .idw files or automates Inventor."
---

# Inventor work

Read the project's instructions first; their limits and file roles override defaults here.

This is the Inventor adapter for the `mech-cad` workflow. Follow that skill's stages and use this adapter for Inventor-specific operations.

## Read the reference for the task

| Task | File |
|---|---|
| Create or change a part, sketch or feature; design a printed or cut part; drawings | [references/part.md](references/part.md) |
| Place or move components, constraints, hardware, variants or copies | [references/assembly.md](references/assembly.md) |
| Review requested fit, interference or strength | [references/inspect.md](references/inspect.md) |
| Route wiring | [references/wiring.md](references/wiring.md) |

Use `inspect.md` as a reference when the user requests a design review.

## Connect with the shared helper

Import [scripts/inv_com.py](scripts/inv_com.py) instead of writing connection, unit, lock or save code again. Its docstring shows the import. Start with the read-only check:

```powershell
python "<skills folder>/inventor/scripts/inv_com.py" status
```

- `attach()` is late-bound; wrap returned objects in `D()` if members look missing (for example `KeyError: '_dispobj_'` or no `ComponentDefinition`), including documents from `Documents.Open`. Out-parameter methods such as `CreateGeometryProxy` may need `_oleobj_.InvokeTypes` with explicit out-argument types.
- `require_doc()` confirms the target by full path and type before writing.
- Do every write and save inside `write_lock()`. If another script holds it, stop and tell the user.
- Run `check_memory()` before large constraint batches.

## Before editing

- Identify the Inventor version, target documents and available automation. Reuse existing project scripts only after reviewing their targets and side effects.
- Establish dimensions, units, target files or features, placement, fit, tolerances and outputs. Read supplied references to fill gaps. If something required is still missing, ambiguous or conflicting, ask concise questions and wait. Assume design values only when the user delegates that decision.
- When a project has an original and a variant, confirm which one to change (or both).
- A redesign of an existing part goes into a copy unless the user says otherwise. When replacing it in an assembly, hide the old one instead of deleting it. Read the variants section of `assembly.md` before any copy.
- Record parameters, references, grounded occurrences, constraint health and `dirty_docs()`. Inspection stays read-only. Preserve unsaved user work and close only documents your script opened.
- A backup `SaveAs` copy can also write dirty referenced files. Check `dirty_docs()` first and ask before saving anyone's unsaved changes.

## Writing and saving

- One writer at a time. The lock covers only scripts using the helper, so also check that no other session or the user is editing the same files.
- Log before and after long COM calls.
- Save only through `save2()` or, for a new file, `save_as()`.
- Never call `Save()` on an assembly. Use `save2()`: `True` when edited references must be saved, `False` when they were saved separately or must stay untouched. Check dirty state of the assembly and changed dependents afterward.
- A slow save may be normal. While it is pending, send no other COM command; watch the process, Inventor CPU and responsiveness, and file timestamps.
- Near-zero CPU with a disabled main window suggests a modal dialog. Read it. For "Primary view representations are locked", OK saves and discards unsaved Primary-view visibility and appearance edits: let the user choose.
- To cancel, stop only the blocked automation process. Keep Inventor and the agent running.

## Delivery

- Native editable files with meaningful names and resolvable references. STEP, STL, screenshots or previews only when requested.
- Use kg for mass; verify conversions at the API boundary.
- Report changed files, verification evidence, save state and everything unverified.

## New lessons

When a verified Inventor behavior would help future projects and is not covered here, tell the user what happened, propose the exact rule, and add it only after they approve. A subagent sends the proposal to its requester. The source of truth is `skills/inventor/` in https://github.com/palaprut/agent-skills-hub: after approval, change it there and reinstall rather than editing only an installed copy. Keep project-specific findings in project context.
