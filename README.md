# QML-Noise

A **modular Python research scaffold** for a hybrid Quantum Machine Learning (QML) + Quantum Graph Neural Network (QGNN) pipeline targeting the `QM9_2000` subset.

## Current scope (Phase 1)

This commit provides architecture and project skeleton only:
- clear package layout
- typed interfaces and dataclass-based configs
- lightweight stubs for each subsystem
- smoke tests for imports and configuration loading

No full scientific training logic is implemented yet.

## Design goals

- Consistency and debuggability over feature breadth
- Stable module interfaces to support phased implementation
- HPC-friendly usage (CLI/config driven, no IDE assumptions)
- Backend and differentiation strategy isolation for future swapping

## Package layout

```text
src/qml_noise/
  config/      # schema + loading + validation
  data/        # preprocessing/cache + dataset abstractions
  models/      # QGNN + hybrid model shells
  quantum/     # backend protocols + quantum layer abstraction
  train/       # trainer orchestration
  eval/        # evaluator interfaces
  reporting/   # plotting/report interfaces
  utils/       # logging + shared helpers
tests/         # smoke tests
docs/          # architecture notes
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest
```

## Assumptions (explicit)

- Quantum backend and differentiation combinations are intentionally configuration-gated.
- Unsupported combinations are expected to raise clear `NotImplementedError` until implemented.
- GPU usage is optional and controlled by runtime config.
