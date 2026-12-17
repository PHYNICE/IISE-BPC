# GPU scheduling and migration | ISG1

This repository provides the Python implementation and inputs for the ten ISG1 instances in Section 6.2, Table 3. Each instance has seven computing nodes, seven jobs, 28 tasks and 12 one-hour periods. The objective is to minimize the sum of idle GPU, tardiness and migration costs.

[ISG1_control.py](ISG1_control.py) contains the compact mixed-integer formulation, both branch-and-price-and-cut (BPC) implementations, the ten constructed instances and the trained IQL weights. The script runs without separate input workbooks or retraining.

## Run the comparison

Use Python 3.11 and a Gurobi license that supports the model size. The verification run used Python 3.11.7 and the package versions in [requirements.txt](requirements.txt). From the repository directory, run the following commands in a fresh Python environment.

```sh
python -m pip install -r requirements.txt
python ISG1_control.py --methods Gurobi Control Enhanced --seconds 30 --output verification --run CheckISG1
```

This command runs all ten instances with one solver thread, seed 0 and a limit of 30 seconds per method and instance. Use a new value for `--run` to start a fresh comparison. Reusing a run identifier resumes matching saved records. For a quick check, append `--cases 1` and use a separate run identifier.

| Script label | Method in Table 3 | Implementation |
| --- | --- | --- |
| `Gurobi` | Gurobi | Direct solution of the strengthened compact formulation |
| `Control` | Basic BPC | Forward dynamic programming, up to 20 columns per iteration, per-period activation bounds and symmetry handling |
| `Enhanced` | Enhanced BPC | Fixed-start activation profiles, accelerated pricing, IQL-guided column selection, interval branching and branch-history checks |

Both BPC variants use the node activation inequality and the aggregate capacity constraint. The enhanced method exploits the fixed task start times in ISG1. Some instances can be solved before an IQL decision is needed.

## Check the results

The script writes `verification/CheckISG1/ISG1_T12.xlsx` and a directory named `verification/CheckISG1/ISG1_T12/` containing the run settings, schedules and individual JSON records. Each record includes the objective value (`z`), lower bound (`lb`), relative gap (`gap`) and termination status (`status`) under `result`.

The command requests three methods and produces 30 solver records. The final counter includes two optional scheduling rules, so a complete three-method run displays `30 of 50`. Check each record for an optimal status and matching bounds before interpreting a feasible cost as an optimum.

In the verification run, all three methods independently returned the following optimal objective values.

| ISG1 instance | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Minimum cost | 1767 | 2106 | 2537 | 1806 | 2520 | 2473 | 1952 | 1586 | 1687 | 2098 |

These reference values are only used for comparison after solving. The solver reads no reference objectives or precomputed schedules.
