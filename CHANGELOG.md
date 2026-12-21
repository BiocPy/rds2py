# Changelog

## Version 0.11.0

- Migrate to scikit-build, support windows builds.

## Version 0.10.0 - 0.10.7

- Added methods to write to RDS/RData files.
- Supports atomic types, generic dictionaries/lists, and **BiocPy objects**.
- Read `symbols` registered in RDS objects.
- Fixed an issue with S4 classes not properly saved as RDS files.
- Implement `save_rds` generic for sparse matrix formats (csc, csr and coo).
- Implement `save_rds` for NumPy scalars.
- Added `register_parser` decorator to dynamically register custom R-to-Python class parser functions.
- Fixed bug where rowdata gets dropped in RSE/SCE rds objects.

## Version 0.9.0 - 0.9.1

- Added support to parse .Rdata/.rda files.
- Bump the version of rds2cpp library.

## Version 0.8.0 - 0.8.1

- Implement parsers for compressed list objects.
- Switch `GenomicRangesList` to the `CompressedGenomicRangesList` implementation.

## Version 0.7.0 - 0.7.3

- All dependencies are now listed under optional, except for numpy and biocutils.
- Pin the version of byteme.
- Fix an issue when trying to access shape of the `MatrixWrapper` objects.
- Fix bug sanitizing empty data frame like objects.

## Version 0.6.1

- Fix name of the attribute that contains names of dimensions in matrices.
- Update relevant tests and generate new rds files to test matrix behavior.

## Version 0.6.0

- chore: Remove Python 3.8 (EOL).
- precommit: Replace docformatter with ruff's formatter.

## Version 0.5.1

- Added parser for delayed sparse objects backed by H5

## Version 0.5.0

- Complete overhaul of the codebase using pybind11
- Streamlined readers for R data types
- Updated API for all classes and methods
- Updated documentation and tests.

## Version 0.4.5

- Switch to pybind11 to implementing the bindings to rds2cpp.
- Update tests, documentation and actions.
- Fix github issue with showing incorrect package version on github pages.

## Version 0.4.4

- Add methods to parse RDS files containing `GenomicRangesList`
- Fix bug in reading strand information; mostly RLE vectors.
- Update tests and documentation

## Version 0.4.0 - 0.4.3

- Migrate to the new class implementations
- Add reader for objects containing genomic ranges

## Version 0.3.0

This release migrates the package to a more palatable Google's Python style guide. A major modification to the package is with casing, all `camelCase` properties, methods, functions and parameters are now `snake_case`.

In addition, docstrings and documentation has been updated to use sphinx's features of linking objects to their types. Sphinx now also documents private and special dunder methods (e.g. `__getitem__`, `__copy__` etc). Intersphinx has been updated to link to references from dependent packages.

Configuration for flake8, ruff and black has been added to pyproject.toml and setup.cfg to be less annoying.

Finally, pyscaffold has been updated to use "myst-parser" as the markdown compiler instead of recommonmark. As part of the pyscaffold setup, one may use pre-commits to run some of the routine tasks of linting and formatting before every commit. While this is sometimes annoying and can be ignored with `--no-verify`, it brings some consistency to the code base.

## Version 0.1

- First implementation
