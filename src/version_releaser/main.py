#! /usr/bin/env python3
from pathlib import Path


from version_releaser.tui import VersionReleaser


def main():
    app = VersionReleaser()
    app.run()

    if app.version and app.changelog:
        pass


if __name__ == "__main__":
    main()
