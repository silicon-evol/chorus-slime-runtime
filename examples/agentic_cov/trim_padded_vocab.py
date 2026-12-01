"""Compatibility entrypoint for chorus.agentic.trim_padded_vocab."""
import importlib
import runpy
import sys

if __name__ == "__main__":
    runpy.run_module("chorus.agentic.trim_padded_vocab", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("chorus.agentic.trim_padded_vocab")
