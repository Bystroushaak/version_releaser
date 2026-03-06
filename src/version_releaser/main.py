#! /usr/bin/env python3
from pathlib import Path


from version_releaser.tui import VersionReleaser
from version_releaser.api import update_project_files


def main():
    app = VersionReleaser()
    app.run()

    if app.version and app.changelog:
        update_project_files(Path.cwd(), app.version, app.changelog)


if __name__ == "__main__":
    main()
