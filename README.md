This script is meant as a `make changelog` target, upon which it presents you with an interactive commandline editor for updating various `version` and `changelog` files at once.

Currently supported formats:

* Debian changelog (date, package name, author and so on).
* `pyproject.toml`

## Controls
Tab to go between widgets. `ctrl+c` to cancel / quit. `ctrl+j` to confirm.

![example.gif](example.gif)

## Build py

[uv](https://docs.astral.sh/uv/) and `pyproject.toml` is used to track dependencies (`uv add dependency`, `uv sync` to create venv), run tests (`uv run pytest`) and test runs (`uv run version-releaser` to run from venv).  

## Build deb

This project can be built as a debian package using the provided [Dockerfile](Dockerfile). If you have
`docker` and `make` installed, only thing you need to do is run:

```bash
make
```

The details of the deb package build process are explained [here](https://opensource.com/article/20/4/package-python-applications-linux).

## License

Distributed under the MIT License. See [LICENSE.txt](LICENSE.txt) for more information.
