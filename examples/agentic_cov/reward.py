"""Compatibility import; use chorus.agentic.reward."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("chorus.agentic.reward")
