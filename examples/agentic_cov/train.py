"""Compatibility import; use chorus.agentic.train."""
import importlib
import sys
import runpy

if __name__ == "__main__":
    runpy.run_module("chorus.agentic.train", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("chorus.agentic.train")
