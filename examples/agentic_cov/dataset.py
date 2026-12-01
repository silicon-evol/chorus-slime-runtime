"""Compatibility import; use chorus.agentic.dataset."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("chorus.agentic.dataset")
