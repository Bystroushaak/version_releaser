#! /usr/bin/env python3
import argparse
from pathlib import Path


from version_releaser.tui import VersionReleaser
from version_releaser.api import update_project_files
from version_releaser.api import load_version_and_changelog


def actual_main(root_dir: Path, edit=False):
    app = VersionReleaser()

    version, changelog, unroll_changelog = load_version_and_changelog(root_dir)
    app.last_version_was = version
    if edit:
        app.version = version
        app.changelog = changelog

    app.run()

    if app.version and app.changelog:
        if edit:
            unroll_changelog()
        update_project_files(root_dir, app.version, app.changelog)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "PATH",
        nargs="?",
        default=Path.cwd(),
        help="""Specify path to update. Default is the directory where this comm\
                and was launched.""",
    )
    parser.add_argument(
        "-e",
        "--edit",
        action="store_true",
        help="Edit existing version / changelog record.",
    )

    args = parser.parse_args()
    actual_main(Path(args.PATH), args.edit)


if __name__ == "__main__":
    main()
