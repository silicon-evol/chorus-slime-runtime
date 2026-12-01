"""Compatibility import; use chorus.agentic.opd_remote_client."""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("chorus.agentic.opd_remote_client")
