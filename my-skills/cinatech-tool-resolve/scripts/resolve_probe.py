#!/usr/bin/env python3
"""Read-only readiness probe for DaVinci Resolve (cinatech-tool-resolve, Step 0).

Prints one JSON object on stdout. Calls only Get*/Is* functions: it does not
set, create, import, export or render anything in Resolve.

UNVERIFIED: written from the vendor's README.md and DaVinciResolveScript.pyi;
not yet run against a live Resolve.
"""
import json
import os
import sys


def _safe(fn, default=None):
    """Call a getter; any failure or missing object becomes `default`."""
    try:
        return fn()
    except Exception:
        return default


def _import_module():
    try:
        import DaVinciResolveScript as dvr
        return dvr, None
    except ImportError:
        pass
    base = os.environ.get("PROGRAMDATA", r"C:\ProgramData")
    modules = os.path.join(base, "Blackmagic Design", "DaVinci Resolve",
                           "Support", "Developer", "Scripting", "Modules")
    if os.path.isdir(modules) and modules not in sys.path:
        sys.path.append(modules)
    try:
        import DaVinciResolveScript as dvr
        return dvr, None
    except Exception as exc:  # ImportError, or a failure loading fusionscript
        return None, "cannot import DaVinciResolveScript (%s); looked in %s" % (exc, modules)


def _frame_rate(obj):
    """Read the timelineFrameRate setting without changing anything."""
    if obj is None:
        return None
    settings = _safe(obj.GetSettings)
    if isinstance(settings, dict) and "timelineFrameRate" in settings:
        return str(settings["timelineFrameRate"])
    value = _safe(lambda: obj.GetSetting("timelineFrameRate"))  # older API name
    return str(value) if value not in (None, "") else None


def probe():
    out = {"connected": False, "product_name": None, "version": None,
           "is_studio": None, "project": None, "timeline": None,
           "timeline_frame_rate": None, "frame_rate_source": None, "reason": None}
    dvr, err = _import_module()
    if dvr is None:
        out["reason"] = err
        return out
    resolve = _safe(lambda: dvr.scriptapp("Resolve"))
    if resolve is None:
        out["reason"] = ("scriptapp('Resolve') returned nothing: Resolve is not running or "
                         "not fully loaded, External scripting is not set to Local, or this "
                         "edition does not allow external scripting")
        return out
    out["connected"] = True
    out["product_name"] = _safe(resolve.GetProductName)
    out["version"] = _safe(resolve.GetVersionString)
    out["is_studio"] = _safe(resolve.IsStudio)
    manager = _safe(resolve.GetProjectManager)
    project = _safe(manager.GetCurrentProject) if manager else None
    if project is None:
        out["reason"] = "connected, but no current project"
        return out
    out["project"] = _safe(project.GetName)
    timeline = _safe(project.GetCurrentTimeline)
    if timeline is not None:
        out["timeline"] = _safe(timeline.GetName)
        out["timeline_frame_rate"] = _frame_rate(timeline)
        out["frame_rate_source"] = "timeline"
    if out["timeline_frame_rate"] is None:
        out["timeline_frame_rate"] = _frame_rate(project)
        out["frame_rate_source"] = "project" if out["timeline_frame_rate"] else None
    if timeline is None:
        out["reason"] = "connected, project open, but no current timeline"
    return out


if __name__ == "__main__":
    print(json.dumps(probe(), ensure_ascii=False, indent=2))
