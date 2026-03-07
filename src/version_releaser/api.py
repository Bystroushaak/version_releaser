import toml
import locale
from typing import Callable
from typing import Iterator
from pathlib import Path
from datetime import datetime as dt


def update_project_files(root_dir: Path, version: str, new_changelog: str):
    for path in _collect_project_files(root_dir):
        if path.name == "changelog":
            update_debian_changelog(path, version, new_changelog)
            print(f"Updated `{path}` with new {version} + new changelog record.")
        elif path.name == "pyproject.toml":
            update_pyproject_toml(path, version)
            print(f"Updated `{path}` to version {version}.")


def load_version_and_changelog(root_dir: Path) -> tuple[str, str, Callable|None]:
    version = ""
    added_changelog_item = ""
    unroll_fn = None

    for path in _collect_project_files(root_dir):
        if path.name == "changelog":
            added_changelog_item, prev_items = _parse_changelog(path.read_text())
            def unroll_changelog():
                path.write_text(prev_items)
            unroll_fn = unroll_changelog

        elif path.name == "pyproject.toml":
            toml_data = toml.load(path.open("r"))
            version = toml_data["project"]["version"]

    return version, added_changelog_item, unroll_fn


def _parse_changelog(changelog: str) -> tuple[str, str]:
    items = []
    changelog_lines = changelog.splitlines()
    for line_no, line in enumerate(changelog_lines):
        line = line.lstrip()
        if line.startswith("*"):
            items.append(line[1:].lstrip())
        elif line.startswith("--"):
            break

    changelog_prev = changelog_lines[line_no + 1 :]

    return "\n".join(items), ("\n".join(changelog_prev)).strip()


def update_pyproject_toml(path: Path, version: str):
    toml_data = toml.load(path.open("r"))
    toml_data["project"]["version"] = version
    toml.dump(toml_data, path.open("wt"))


def update_debian_changelog(path: Path, version: str, new_changelog_record: str):
    previous_records = path.read_text()

    username, email = _find_last_username_and_email(previous_records)
    package_name = _find_package_name(previous_records)

    new_changelog_record = _reprocess_the_records_to_debian_format(new_changelog_record)

    locale.setlocale(locale.LC_TIME, "C")
    date_str = dt.now().astimezone().strftime("%a, %d %b %Y %H:%M:%S %z")

    new_record = f"""{package_name} ({version}) stable; urgency=medium

{new_changelog_record}

 -- {username} <{email}>  {date_str}

"""

    path.write_text(new_record + previous_records)


def _find_last_username_and_email(changelog: str) -> tuple[str, str]:
    signatures = [x for x in changelog.splitlines() if x.lstrip().startswith("--")]
    last_email_line = signatures[0]

    username_email = last_email_line.split(">", 1)[0]
    username, email = username_email.split("<", 1)

    username = username.replace("--", "").strip()

    return username, email


def _find_package_name(changelog: str) -> str:
    signatures = [x for x in changelog.splitlines() if "(" in x]
    return signatures[0].split("(", 1)[0].strip()


def _reprocess_the_records_to_debian_format(new_changelog: str) -> str:
    lines = new_changelog.strip().splitlines()
    lines = [x if x.strip().startswith("*") else f"  * {x}" for x in lines]

    return "\n".join(lines)


def _collect_project_files(root_dir: Path, skip_tests: bool = True) -> Iterator[Path]:
    for path in root_dir.rglob("*"):
        if not path.is_file():
            continue

        if skip_tests and "tests/" in str(path):
            continue

        if path.name == "changelog" and path.parent.name == "debian":
            yield path

        elif path.name == "pyproject.toml":
            yield path
