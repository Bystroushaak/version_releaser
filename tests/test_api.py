import tempfile
from pathlib import Path

from pytest import fixture
from freezegun import freeze_time

from version_releaser.api import _parse_changelog
from version_releaser.api import _find_package_name
from version_releaser.api import _collect_project_files
from version_releaser.api import _find_last_username_and_email
from version_releaser.api import update_pyproject_toml
from version_releaser.api import update_debian_changelog

current_dir = Path(__file__).parent


@fixture()
def pyproject_toml_path():
    with tempfile.NamedTemporaryFile(mode="wt", delete=True) as tmp_file:
        pyproject_toml = current_dir / "data/pyproject.toml"
        tmp_file.write(pyproject_toml.read_text())
        tmp_file.flush()
        tmp_file.seek(0)

        yield Path(tmp_file.name)


@fixture()
def changelog_path():
    with tempfile.NamedTemporaryFile(mode="wt", delete=True) as tmp_file:
        pyproject_toml = current_dir / "data/changelog"
        tmp_file.write(pyproject_toml.read_text())
        tmp_file.flush()
        tmp_file.seek(0)

        yield Path(tmp_file.name)


def test_update_pyproject_toml(pyproject_toml_path):
    assert (
        pyproject_toml_path.read_text().strip()
        == """
[project]
name = "version-releaser"
version = "1"
""".strip()
    )

    update_pyproject_toml(pyproject_toml_path, "2")

    assert (
        pyproject_toml_path.read_text().strip()
        == """
[project]
name = "version-releaser"
version = "2"
""".strip()
    )


def test__find_last_username_and_email(changelog_path):
    assert _find_last_username_and_email(changelog_path.read_text()) == (
        "Bystroushaak",
        "bystrousak@kitakitsune.org",
    )


def test__find_package_name(changelog_path):
    assert _find_package_name(changelog_path.read_text()) == ("version-releaser")


def test_update_deb_changelog(changelog_path):
    assert (
        changelog_path.read_text().strip()
        == """
version-releaser (0.0.1) stable; urgency=medium

  * Created.

 -- Bystroushaak <bystrousak@kitakitsune.org>  Sun, 01 Mar 2026 21:37:00 +0100
""".strip()
    )

    with freeze_time("2026-03-06"):
        update_debian_changelog(
            changelog_path, "1.0.0", "Whatever\nAnything\n  * Something"
        )

    assert (
        changelog_path.read_text().strip()
        == """
version-releaser (1.0.0) stable; urgency=medium

  * Whatever
  * Anything
  * Something

 -- Bystroushaak <bystrousak@kitakitsune.org>  Fri, 06 Mar 2026 00:00:00 +0100

version-releaser (0.0.1) stable; urgency=medium

  * Created.

 -- Bystroushaak <bystrousak@kitakitsune.org>  Sun, 01 Mar 2026 21:37:00 +0100
""".strip()
    )


def test__collect_project_files():
    dir = current_dir / "data/project_files_search/"

    assert sorted(_collect_project_files(dir, skip_tests=False)) == [
        Path(dir / "debian/changelog"),
        Path(dir / "pyproject.toml"),
    ]


def test__parse_changelog():
    changelog = """version-releaser (1.0.0) stable; urgency=medium

  * Whatever
  * Anything
  * Something

 -- Bystroushaak <bystrousak@kitakitsune.org>  Fri, 06 Mar 2026 00:00:00 +0100"""

    assert _parse_changelog(changelog) == (
        """Whatever
Anything
Something""",
        "",
    )


def test__parse_changelog():
    changelog = """
version-releaser (1.0.0) stable; urgency=medium

  * Whatever

 -- Bystroushaak <bystrousak@kitakitsune.org>  Fri, 06 Mar 2026 00:00:00 +0100
 
version-releaser (1.0.0) stable; urgency=medium

  * Anything

 -- Bystroushaak <bystrousak@kitakitsune.org>  Fri, 06 Mar 2026 00:00:00 +0100
"""

    assert _parse_changelog(changelog) == (
        """Whatever""",
        """version-releaser (1.0.0) stable; urgency=medium

  * Anything

 -- Bystroushaak <bystrousak@kitakitsune.org>  Fri, 06 Mar 2026 00:00:00 +0100""",
    )
