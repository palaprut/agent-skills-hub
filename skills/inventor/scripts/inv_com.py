"""Shared helpers for driving a running Autodesk Inventor over COM.

Use from a task script:

    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path.home() / ".claude/skills/inventor/scripts"))
    from inv_com import *

    app = attach()
    doc = require_doc(app, r"C:\\...\\Model.iam", ASSEMBLY)
    with write_lock("move rear monitor") as lock:
        check_memory()
        ...edit...
        save2(doc, False, lock)

Read-only status:  python inv_com.py status
"""
import contextlib
import ctypes
import datetime
import json
import os
import pathlib
import sys
import uuid

PART, ASSEMBLY, DRAWING = 12290, 12291, 12292

LOCK_PATH = pathlib.Path(
    os.environ.get("INVENTOR_LOCK_PATH")
    or pathlib.Path(os.environ.get("LOCALAPPDATA", pathlib.Path.home())) / "inventor-skill" / "write.lock"
)


def log(*parts):
    print(datetime.datetime.now().strftime("%H:%M:%S"), *parts, flush=True)


def mm(value):
    """Millimetres to Inventor's internal centimetres."""
    return value / 10.0


def to_mm(value):
    return value * 10.0


# --- connection -------------------------------------------------------------

def D(obj):
    """Re-wrap a COM object as late-bound.

    Early-bound gen_py wrappers expose only the base interface (for example a
    Document without ComponentDefinition). Late binding avoids that.
    """
    from win32com.client import dynamic
    return dynamic.Dispatch(getattr(obj, "_oleobj_", obj))


def attach():
    """Attach to the running Inventor. Never starts a new instance."""
    import pythoncom
    try:
        unknown = pythoncom.GetActiveObject("Inventor.Application")
    except pythoncom.com_error as error:
        raise RuntimeError("Cannot attach: no running Inventor is available to this process.") from error
    return D(unknown.QueryInterface(pythoncom.IID_IDispatch))


def _norm(path):
    return os.path.normcase(os.path.abspath(path))


def documents(app):
    docs = app.Documents
    return [D(docs.Item(i)) for i in range(1, docs.Count + 1)]


def find_doc(app, path):
    """Return the already loaded document at this full path, or None."""
    wanted = _norm(path)
    for doc in documents(app):
        name = doc.FullFileName
        if name and _norm(name) == wanted:
            return doc
    return None


def require_doc(app, path, doc_type):
    """Confirm the intended document by full path and type before writing."""
    doc = find_doc(app, path)
    if doc is None:
        raise RuntimeError(f"Document is not loaded in Inventor: {path}")
    if doc.DocumentType != doc_type:
        raise RuntimeError(f"Wrong document type {doc.DocumentType} (expected {doc_type}): {path}")
    return doc


def dirty_docs(app):
    """Full names of loaded documents with unsaved changes."""
    return [d.FullFileName or d.DisplayName for d in documents(app) if d.Dirty]


# --- resources --------------------------------------------------------------

class _MemoryStatus(ctypes.Structure):
    _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
        (name, ctypes.c_ulonglong)
        for name in ("total_phys", "avail_phys", "total_commit", "avail_commit",
                     "total_virtual", "avail_virtual", "avail_extended")
    ]


def memory():
    """Return (commit percent used, free commit in GB)."""
    status = _MemoryStatus()
    status.length = ctypes.sizeof(status)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        raise ctypes.WinError()
    used = 100.0 * (1 - status.avail_commit / status.total_commit)
    return used, status.avail_commit / 2**30


def check_memory(max_percent=90.0, min_free_gb=2.0):
    """Stop before a large batch when memory is tight.

    Raise the limits only when the user accepted that for the current task.
    """
    used, free = memory()
    log(f"commit used {used:.1f}%, free {free:.1f} GB")
    if used > max_percent or free < min_free_gb:
        raise RuntimeError("Memory is too tight for a large Inventor operation.")


# --- single-writer lock -----------------------------------------------------

@contextlib.contextmanager
def write_lock(task):
    """Allow one cooperating script at a time to write to Inventor.

    Covers only scripts that use this helper, and only while the script runs.
    It does not block manual edits or other scripts. A leftover lock is never
    taken over automatically: the dead script's COM call may still be running.
    """
    LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    info = {"token": uuid.uuid4().hex, "pid": os.getpid(), "task": task, "cwd": os.getcwd(),
            "since": datetime.datetime.now().isoformat(timespec="seconds")}
    try:
        with open(LOCK_PATH, "x", encoding="utf-8") as handle:
            json.dump(info, handle)
    except FileExistsError:
        holder = LOCK_PATH.read_text(encoding="utf-8", errors="replace")
        raise RuntimeError(
            f"Another script holds the Inventor write lock: {holder}\n"
            f"Stop and tell the user. Delete {LOCK_PATH} only after confirming that "
            "process has ended and Inventor is idle with no open dialog."
        ) from None
    try:
        yield info["token"]
    finally:
        if _lock_token() == info["token"]:
            LOCK_PATH.unlink()


def _lock_token():
    try:
        return json.loads(LOCK_PATH.read_text(encoding="utf-8")).get("token")
    except (OSError, ValueError):
        return None


# --- saving -----------------------------------------------------------------

def save2(doc, save_dependents, lock):
    """Save an existing document with Save2. Requires the write lock.

    A modal dialog (for example "Primary view representations are locked") can
    still block this call; see SKILL.md.
    """
    if lock is None or _lock_token() != lock:
        raise RuntimeError("save2 requires the active write_lock token.")
    path = doc.FullFileName
    if not path or not os.path.exists(path):
        raise RuntimeError("save2 is only for documents already saved to disk.")
    log(f"Save2({save_dependents}) start: {path}")
    doc.Save2(save_dependents)
    log(f"Save2 returned; dirty={bool(doc.Dirty)}")


def save_as(doc, path, save_copy_as, lock):
    """SaveAs to a new path. Requires the write lock."""
    if lock is None or _lock_token() != lock:
        raise RuntimeError("save_as requires the active write_lock token.")
    log(f"SaveAs start: {path}")
    doc.SaveAs(path, save_copy_as)
    log("SaveAs returned")


def documents_of(doc):
    refs = doc.AllReferencedDocuments
    return [refs.Item(i) for i in range(1, refs.Count + 1)]


# --- command line -----------------------------------------------------------

def _status():
    used, free = memory()
    log(f"commit used {used:.1f}%, free {free:.1f} GB")
    log("write lock:", LOCK_PATH.read_text(encoding="utf-8") if LOCK_PATH.exists() else "free")
    app = attach()
    log("Inventor", app.SoftwareVersion.DisplayVersion)
    active = app.ActiveDocument
    log("active:", D(active).FullFileName if active is not None else "none")
    docs = documents(app)
    log("loaded documents:", len(docs))
    for doc in docs:
        if doc.Dirty:
            log("  dirty:", doc.FullFileName or doc.DisplayName)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] != ["status"]:
        sys.exit("usage: python inv_com.py status")
    try:
        _status()
    except RuntimeError as error:
        sys.exit(str(error))
