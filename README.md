# core-metric-collector

> Lightweight Python CLI utility (13ccc5) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/felixwashington/core-metric-collector.git
cd core-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "pulse, ledger, prism"
metric-collector --verbose
```

## Highlights

- Build `0.4.0` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 felixwashington.
