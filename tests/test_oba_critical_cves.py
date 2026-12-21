"""
Static tests for transit-board#23: pinned OBA base and guarded jar swaps.

Reads docker-compose.yml and oba-app/Dockerfile as text (no Docker invocation).
"""
import os
import re
import yaml

HERE = os.path.dirname(__file__)


def test_compose_base_context_pinned_to_sha():
    with open(os.path.join(HERE, "..", "docker-compose.yml")) as f:
        context = yaml.safe_load(f)["services"]["oba_app_base"]["build"]["context"]
    assert re.search(r"#[0-9a-f]{40}:oba$", context)
    assert "#main" not in context
