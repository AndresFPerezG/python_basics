# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository overview

This is a personal Python learning repository ("Python Basics"). It currently contains a single script, `variables_data_types.py`, which demonstrates core Python variable and data type concepts (int, float, string, bool, set, dict, tuple, list, range, None) along with `type()` and `isinstance()` checks.

There is no build system, package manager, dependency file, test suite, or linter configured. There is no git repository initialized yet.

## Running the code

Run any script directly with Python 3:

```bash
python3 variables_data_types.py
```

## Conventions observed in this repo

- Section headers within scripts are marked with `'='*60`-style string literals followed by a title string (these are unassigned expression statements used as visual dividers, not docstrings/comments).
- Exploratory/demo code is often left commented out (e.g. wrapped in a `"""..."""` block) rather than deleted, so past examples remain visible for reference.
- Spanish is used for some variable values (e.g. `nombre`, `edad`, `estatura`, `ciudad`) reflecting the author's language; keep this in mind when reading or extending example data.

As this repository grows, expect additional standalone topic scripts (e.g. control flow, functions, OOP) following the same single-file, heavily-commented teaching style rather than a package/module structure.
