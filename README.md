This script is meant as a `make changelog` target, upon which it presents you with an interactive editor for updating `version` and `changelog`. After saving, it updates changelog and versions in different formats.

## Build

This project can be built as a debian package using the provided [Dockerfile](Dockerfile). If you have
`docker` and `make` installed, only thing you need to do is run:

```bash
make
```

The details of the deb package build process are explained [here](https://opensource.com/article/20/4/package-python-applications-linux).

## License

Distributed under the MIT License. See [LICENSE.txt](LICENSE.txt) for more information.
