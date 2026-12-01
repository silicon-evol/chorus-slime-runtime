"""Compatibility import; use chorus.agentic.data_source."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("chorus.agentic.data_source")
