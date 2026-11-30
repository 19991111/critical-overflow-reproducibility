# When Pooled Models Misprice Capacity Under Online Routing

## Download and verify

Download `nrl_reproducibility_package.zip` from the [capacity-planning release](https://github.com/19991111/critical-overflow-reproducibility/releases/tag/capacity-planning-v2026.11). On Linux, verify the archive before you extract it.

```sh
printf '%s  %s\n' \
  'c9d1f49827b82801d3547ba0fd3e851d2979b54ab4fc3ad61664e932fe2eabb5' \
  'nrl_reproducibility_package.zip' | sha256sum --check
unzip nrl_reproducibility_package.zip
cd nrl_reproducibility_package
```

The checksum command should print `nrl_reproducibility_package.zip: OK`. Extract the archive in a fresh directory.

## Run the checks

Use Python 3. The checks use the standard library.

```sh
python3 -B reproduce_checks.py
python3 -B scripts/verify_sprint_extensions.py --test-tamper
```

The first command should end with `ALL EXTERNAL REPRODUCIBILITY CHECKS PASSED.` The second should report `9/9 corrupted datasets rejected deterministically`.

The checks recompute selected exact recursions, interval bounds, and numerical ODE solutions. They verify 72 data file hashes and check the saved simulation and 27-day Google Borg replay summaries. Raw Google Borg task-event shards are available from the original trace source cited in the paper. These commands use the saved summaries for the Borg and Monte Carlo results.

## Regenerate the six figures

Install NumPy and Matplotlib in a Python virtual environment. Put a C++17-capable `g++` on your path. Run these commands from the extracted archive.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install numpy matplotlib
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
