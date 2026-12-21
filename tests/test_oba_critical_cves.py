"""
Static tests for transit-board#23: pinned OBA base and guarded jar swaps.

Reads docker-compose.yml and oba-app/Dockerfile as text (no Docker invocation).
"""
import os
import re
import pytest
import yaml
from test_oba_app_access_log_pattern import _load_dockerfile, _parse_run_instructions

HERE = os.path.dirname(__file__)
ROOT_LIB = "/usr/local/tomcat/webapps/ROOT/WEB-INF/lib"
FED_LIB = "/usr/local/tomcat/webapps/onebusaway-transit-data-federation-webapp/WEB-INF/lib"


def _swap_run(old_jar):
    runs = [r for r in _parse_run_instructions(_load_dockerfile()) if old_jar in r]
    assert len(runs) == 1, f"expected one RUN step swapping {old_jar}"
    return runs[0]


def test_compose_base_context_pinned_to_sha():
    with open(os.path.join(HERE, "..", "docker-compose.yml")) as f:
        context = yaml.safe_load(f)["services"]["oba_app_base"]["build"]["context"]
    assert re.search(r"#[0-9a-f]{40}:oba$", context)
    assert "#main" not in context


def test_dockerfile_swaps_commons_collections():
    run = _swap_run("commons-collections-3.2.jar")
    assert "commons-collections-3.2.2.jar" in run
    assert ROOT_LIB in run and FED_LIB in run


def test_dockerfile_swaps_freemarker():
    run = _swap_run("freemarker-2.3.31.jar")
    assert "freemarker-2.3.35.jar" in run
    assert ROOT_LIB in run and FED_LIB not in run


@pytest.mark.parametrize("old_jar", ["commons-collections-3.2.jar", "freemarker-2.3.31.jar"])
def test_dockerfile_verifies_checksums(old_jar):
    run = _swap_run(old_jar)
    assert re.search(r"wget .*\.jar.*\n.*echo \"[0-9a-f]{64}  .*\" \| sha256sum -c -", run)


@pytest.mark.parametrize("old_jar", ["commons-collections-3.2.jar", "freemarker-2.3.31.jar"])
def test_dockerfile_guards_missing_jar(old_jar):
    assert re.search(rf"test -f \S*{re.escape(old_jar)} \|\| exit 1", _swap_run(old_jar))


def test_dockerfile_server_xml_guard_kept():
    text = _load_dockerfile()
    assert "grep -qF 'pattern=\"%h %l %u %t &quot;%r&quot; %s %b\"' /usr/local/tomcat/conf/server.xml" in text
    assert "grep -qF 'pattern=\"%h %l %u %t &quot;%m %U %H&quot; %s %b\"' /usr/local/tomcat/conf/server.xml" in text
