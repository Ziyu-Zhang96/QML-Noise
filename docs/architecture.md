# Architecture (Phase 1 Skeleton)

## Intent

This project is organized for phased implementation of a hybrid QML + QGNN pipeline.
The current phase intentionally prioritizes clear interfaces and safe extension points.

## Modules and responsibilities

- `qml_noise.config`: dataclass schema, YAML loader, assumption validation.
- `qml_noise.data`: preprocessing hooks, cache manifest, dataset abstraction.
- `qml_noise.quantum`: backend protocol and torch quantum layer wrapper.
- `qml_noise.models`: classical encoder + hybrid model composition.
- `qml_noise.train`: trainer shell.
- `qml_noise.eval`: evaluator shell.
- `qml_noise.reporting`: reporting and plotting facades.
- `qml_noise.utils`: cross-cutting utilities (logging).

## Backend and differentiation assumptions

Only selected backend + differentiation modes are validated as allowable in this phase.
Unsupported combinations intentionally fail early in config loading via `NotImplementedError`.

## HPC orientation

- No IDE assumptions.
- `pathlib`-first path handling.
- Config-driven run entry point (`qml_noise.main`).
