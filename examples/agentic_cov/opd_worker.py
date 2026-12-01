"""Compatibility import; use chorus.agentic.opd_worker."""
import importlib
import sys
import runpy

if __name__ == "__main__":
    runpy.run_module("chorus.agentic.opd_worker", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("chorus.agentic.opd_worker")
