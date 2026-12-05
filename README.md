# Beam Bridge Simulator

A Python tool developed for the University of Toronto’s CIV102 bridge design project. It analyzes matboard bridges under moving train loads to help compare designs and predict failure.

## Features

- Calculates cross-sectional area, centroid, and second moment of area.
- Supports different cross-sections along the bridge.
- Generates shear-force and bending-moment envelopes.
- Checks tension, compression, matboard shear, glue shear, and four local buckling modes.
- Reports minimum factors of safety, critical locations, and estimated failure loads.
- Plots factor-of-safety diagrams using Matplotlib.

## Getting Started

Requires **Python 3.12+** and **Matplotlib**:

```bash
python -m pip install matplotlib
```

Define your bridge in `bridge_design.py` and adjust material properties, bridge dimensions, and train parameters in `constants.py`.

Run the simulation:

```bash
python main.py
```

Results appear in the terminal, with graphs displayed when a trial predicts failure.

## Main Files

- `bridge_design.py` — Cross-section geometry, glue interfaces, and buckling regions.
- `constants.py` — Material properties, bridge dimensions, and train geometry.
- `cross_section_analysis/` — Section properties and failure capacities.
- `passage_simulation/` — Moving-load analysis, factors of safety, and plotting.
- `main.py` — Runs the simulation.

## Assumptions

The simulator uses static, linear-elastic beam analysis. Results are estimates and should be checked against hand calculations and physical testing. Construction imperfections, dynamic effects, and splice failures are not explicitly modeled.