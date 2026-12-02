# Program adapters

An adapter is a separate skill for one program. It holds how-to details; the workflow and checklist stay in `mech-cad`.

## Before automating a program with no adapter

1. Identify the installed program, version and its automation interface (COM, Python API, macro language, command line or file library).
2. Start read-only: open or attach, list documents, report units and health. Do not start a second instance or close the user's documents.
3. Ask the user before the first write, and test writes and saves on a copy.
4. After a working method is verified, propose an adapter skill with the sections below. Create it only after the user approves.

## What an adapter defines

- **Connect:** how to attach to the running program and a read-only status command.
- **Target:** how to confirm the intended document by full path and type.
- **Units:** internal units and conversion at the API boundary.
- **Writing:** single-writer lock, safe save method, dialogs that can block automation and how to recognize them.
- **Health queries:** sketch definition, feature errors, relation health, degrees of freedom, interference, and which tools give false results.
- **Exports:** methods, settings and known quirks of the output files.

## File-level work without a CAD program

- **DXF:** a library such as `ezdxf` (check it is installed). Keep units and scale 1:1, close contours, and keep the layer convention the project uses.
- **STL and 3MF:** use the `fdm-print` skill and its `mesh_tool.py`. Check which slicer is installed before relying on one.
- Never overwrite a source CAD file with a converted mesh or a re-imported export.
