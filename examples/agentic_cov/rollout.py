"""Compatibility import; use chorus.agentic.rollout."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("chorus.agentic.rollout")
