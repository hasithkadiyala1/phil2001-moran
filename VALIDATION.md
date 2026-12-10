# Executed validation

## Re-audit — December 9, 2026

**41 tests passed in 12.86 seconds**, including all specialist cross-checks and 100,000 seeded Monte Carlo runs. The original 39 tests passed before changes; expanded testing found and fixed a Streamlit slider error when Independent runs = 1. Added regressions cover a single trajectory, absorbing boundary populations, custom negative payoffs, session isolation, and the workload limit. Full re-audit output: `audit-test-results.txt`.

The source repository was published on December 7: https://github.com/hasithkadiyala1/phil2001-moran. A public interactive deployment is a separate step; its status must be verified independently.

## Original build — December 7, 2026

## Mathematical checks

Final command: `python -m pytest -v -s`.

**39 tests passed in 4.06 seconds; no skipped tests.** Environment: macOS ARM64, Python 3.9.6, NumPy 2.0.2, SciPy 1.13.1, Streamlit 1.50.0, pytest 8.4.2, EGTtools 0.1.13.5. `requirements-tested.txt` records the complete environment; ordinary installation should use the smaller requirements files. The complete passing output is saved in `test-results.txt`.

Checks include neutral fixation for N=2,10,20,100 and every initial count, constant relative fitness r=0.5,1.01,1.5,3, independent SciPy absorbing-chain solutions for five matrices, and 12 EGTtools comparisons (four games at β=0,0.1,0.2). All comparisons passed.

The compiled EGTtools `PairwiseComparison` call initially crashed with a segmentation fault in this environment. The final optional test instead uses EGTtools' Python `StochDynamics` analytical implementation, which passed all 12 comparisons. This compares fixation probabilities only: its pairwise-comparison event timings are not those of the Moran simulator. EGTtools is not used in the app's implementation. If it is not installed, its optional test module is skipped; the other tests remain available.

## Monte Carlo verification

Each experiment used N=10, one initial A, 20,000 independent runs, and a 20,000-step cap. **All 100,000 runs absorbed; none were censored.** Values below are percentages except the seed.

| Experiment | β | Seed | Estimated fixation | Exact fixation | 95% Wilson interval |
|---|---:|---:|---:|---:|---:|
| Neutral | 0 | 2026 | 10.3000% | 10.0000% | 9.8863%–10.7289% |
| Constant advantage, A payoff 1, B payoff 0 | 0.4 | 2027 | 33.4750% | 33.5831% | 32.8242%–34.1321% |
| Prisoner's Dilemma | 0.2 | 2028 | 1.1850% | 1.1859% | 1.0441%–1.3446% |
| Stag Hunt | 0.2 | 2029 | 1.5850% | 1.5555% | 1.4210%–1.7676% |
| Hawk–Dove | 0.3 | 2030 | 18.5550% | 19.1020% | 18.0223%–19.0998% |

The Hawk–Dove exact value lies just outside this particular 95% interval. This is an expected possibility for a finite random sample, not a reason to hide or replace the seed. All five errors are within the predeclared five-standard-error test threshold. Approximate theoretical standard errors, in percentage points: 0.2121, 0.3340, 0.0765, 0.0875, 0.2780 respectively.

## Interface smoke test

Streamlit's AppTest executed the app, ran the default experiment, switched through PD, Stag Hunt, Hawk–Dove and Custom, ran each, and forced a zero-step unfinished experiment to verify its warning. No app exceptions occurred. The initial test script used positional controls incorrectly; it was corrected to select by label, and the final suite passed.

A real Streamlit server was started on `127.0.0.1:8501`. Its health endpoint returned `ok`, and the root page returned successfully. This establishes server startup and scripted interface operation. It is not a claim of a manual visual or mobile-browser audit; the browser automation connection timed out.

## Publication status at the original build and scope

At the time of the original build report, no repository was published and no public app was deployed. The repository was subsequently published on December 7, as noted above. GitHub CLI was unavailable and browser access timed out before authentication could be verified. Upload instructions and all source files are supplied. No GitHub Actions run is claimed; the workflow is ready to run after upload.

Only Project #4 was implemented. No course website or second project was built. Optional mutation, three strategies, and published spite experiments are outside this implementation. Extremely long-lived coexistence can produce unfinished runs, explicitly reported in the app.
