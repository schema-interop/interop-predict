# interop-predict

[![CI](https://github.com/schema-interop/interop-predict/actions/workflows/tests.yml/badge.svg)](https://github.com/schema-interop/interop-predict/actions/workflows/tests.yml)
[![Documentation](https://img.shields.io/badge/docs-online-blue?labelColor=gray)](https://schema-interop.github.io/interop-predict/)
[![Usage](https://img.shields.io/badge/usage-guide-blue?labelColor=gray)](https://github.com/schema-interop/interop-predict/blob/HEAD/docs/usage.md)
[![License](https://img.shields.io/badge/license-view-blue?labelColor=gray)](https://github.com/schema-interop/interop-predict/blob/HEAD/LICENSE)
![Tool Type](https://img.shields.io/badge/tool%20type-Command--line%20tool%20%7C%20Library-blue?labelColor=gray)

Predicting interoperability across bioinformatics databases and workflows

## Purpose

A tool for assessing whether described bioinformatics components can connect in a planned scenario. Predictions describe the support available in the metadata and the uncertainty that remains.


## Research Topics

- [Bioinformatics](http://edamontology.org/topic_0091)
- [Workflows](http://edamontology.org/topic_0769)

## Installation

Install from a source checkout:

```bash
uv sync
```

## Usage

```bash
uv run python -m interop_predict
```

## Functions

<details>
<summary>Data retrieval</summary>

```yaml
# biotools-function
operation:
- term: "Data retrieval"
  uri: "http://edamontology.org/operation_2422"
input:
- data:
    term: "Data"
    uri: "http://edamontology.org/data_0006"
  format:
  - term: "JSON"
    uri: "http://edamontology.org/format_3464"
output:
- data:
    term: "Resource metadata"
    uri: "http://edamontology.org/data_2337"
  format:
  - term: "JSON"
    uri: "http://edamontology.org/format_3464"
```

</details>

<details>
<summary>Comparison</summary>

```yaml
# biotools-function
operation:
- term: "Comparison"
  uri: "http://edamontology.org/operation_2424"
input:
- data:
    term: "Resource metadata"
    uri: "http://edamontology.org/data_2337"
output:
- data:
    term: "Report"
    uri: "http://edamontology.org/data_2048"
  format:
  - term: "JSON"
    uri: "http://edamontology.org/format_3464"
```

</details>

## Documentation

Read the [project documentation](https://schema-interop.github.io/interop-predict/).

- User guide: installation, configuration, usage, and examples
- Developer guide: development, tests, contribution, and reference

## Platform support

- Platform independent

## Development

Set up the development environment with:

```bash
uv sync --all-extras
```
Run the configured checks:

```bash
uv run ruff format --check .
uv run ruff check .
uv run mypy src
uv run python -m pytest
```
See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the contribution and code-review policy.

## Citation

If you use this software, cite it using [`CITATION.cff`](CITATION.cff).

## Legal and Licensing

This project is licensed under `Apache-2.0`. See `LICENSE` for the full license text.

<!-- rs-files-templates:README:end -->
<!-- Add project-specific README content below this line; it is preserved when the generated README is refreshed. -->
