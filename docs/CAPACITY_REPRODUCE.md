# When Pooled Models Misprice Capacity Under Online Routing

## Quick start

Use Linux and Python 3.11 or later. The checks use the Python standard library.

```sh
git clone --depth 1 https://github.com/19991111/critical-overflow-reproducibility.git
cd critical-overflow-reproducibility
python3 -B tools/reproduce_capacity.py --out runs/capacity
```

The runner downloads the [fixed release](https://github.com/19991111/critical-overflow-reproducibility/releases/tag/capacity-planning-v2026.11), verifies its SHA-256 checksum, and extracts it to `runs/capacity/nrl_reproducibility_package/`. Allow several minutes for the checks. Use a new output directory for each run.

A successful run prints `ALL EXTERNAL REPRODUCIBILITY CHECKS PASSED.` and `9/9 corrupted datasets rejected deterministically`. The checks recompute selected exact recursions, interval bounds, and numerical solutions to ordinary differential equations. They also verify 72 data file hashes and check the archived simulation and 27-day Google Borg summaries. These checks use the saved summaries for the Borg and Monte Carlo results. The [Google cluster trace documentation](https://github.com/google/cluster-data/blob/master/ClusterData2011_2.md) describes the original dataset.

### Use a local archive or extract only

Download the [ZIP](https://github.com/19991111/critical-overflow-reproducibility/releases/download/capacity-planning-v2026.11/nrl_reproducibility_package.zip) if you need to transfer it to another machine. Pass its path to the runner. To prepare files for plotting, add `--prepare-only`.

```sh
python3 -B tools/reproduce_capacity.py --archive /path/to/nrl_reproducibility_package.zip --out runs/capacity-offline
```

### Run the ZIP directly

If you downloaded the ZIP without cloning the repository, run these commands in a fresh directory that contains the ZIP.

```sh
printf '%s  %s\n' \
  'c9d1f49827b82801d3547ba0fd3e851d2979b54ab4fc3ad61664e932fe2eabb5' \
  'nrl_reproducibility_package.zip' | sha256sum --check &&
unzip nrl_reproducibility_package.zip &&
cd nrl_reproducibility_package &&
python3 -B reproduce_checks.py &&
python3 -B scripts/verify_sprint_extensions.py --test-tamper
```

## Regenerate the six figures

Enter the extracted `nrl_reproducibility_package/` directory. The first line below uses the quick-start output path. Figure generation uses Python 3.13, a C++17 compiler, and the package versions below. The tested environment used Python 3.13.5 and GCC 14.2.0.

```sh
cd runs/capacity/nrl_reproducibility_package
python3.13 -m venv .venv
.venv/bin/python -m pip install numpy==2.5.5 matplotlib==3.11.2
MPLBACKEND=Agg .venv/bin/python -B src/plotting/capacity_figures.py --out-dir ../figures
```

| Figure in the paper | File in `../figures/` |
| --- | --- |
| 1. Four-server mechanism | `fig2_decoupling_stranding_mechanism.pdf` |
| 2. Server and pooled capacity valuation | `fig5_valuation_hierarchy.pdf` |
| 3. Stochastic demand and threshold reversal | `fig1_stochastic_reversal_phase.pdf` |
| 4. Cross-pool routing and capacity | `fig3_capacity_flexibility_frontier.pdf` |
| 5. Capacity decision procedure | `fig6_operational_decision_map.pdf` |
| 6. Multiple scales and Borg replay | `fig4_multiscale_and_trace_diagnostic.pdf` |

See the archive's `README.md` for the table-to-data map and the individual verification scripts. The archive includes the simulation and calibration source under `src/`.
