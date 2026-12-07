# Evolution & Chance Simulator

**PHIL 2001 · Project #4 — Small Populations and Chance**

A small population can lose a successful strategy just through bad luck. This app lets you watch that happen, repeat the experiment, and compare the results with an exact mathematical prediction. It is an independently implemented Python Moran birth–death simulator, with a Streamlit interface.

## Start here (no coding experience needed)

1. Install Python 3.11 from https://www.python.org/downloads/ (on Windows, select “Add Python to PATH”). Python 3.9 also works with the tested package versions.
2. Download this repository as a ZIP and unzip it.
3. Open Terminal (Mac) or PowerShell (Windows). Type `cd `, followed by the folder containing this README. On Mac you can drag the folder into Terminal after typing `cd `.
4. Run these commands, one line at a time:

**Mac / Linux**
```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

**Windows PowerShell** (activation is unnecessary)
```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

A browser window opens, usually at http://localhost:8501. Keep the terminal open while using the app. Press Ctrl+C in the terminal to stop it. This is a server-based Streamlit app; GitHub Pages alone cannot run it.

## First experiment: see chance at work

Choose **Neutral**, population **20**, initial A **1**, **1,000 runs**, and seed **42**, then press **Run experiment**. The exact chance of A taking over is **5%**. The observed proportion will vary. The 95% interval shows sampling uncertainty; it is not a guarantee that this particular interval contains the truth.

Change the seed and repeat. Increase the number of runs for a more precise estimate. Increase the step limit if some runs remain unfinished. An unfinished run is neither an extinction nor a fixation. The app reports bounds for these unknown outcomes and an uncertainty envelope, instead of silently dropping them.

Use the payoff boxes to enter any finite 2×2 symmetric game. The payoff is to the row strategy against the column strategy; the opponent uses the same matrix from its own perspective. A represents cooperate in Prisoner’s Dilemma, stag in Stag Hunt, and hawk in Hawk–Dove. The neutral preset has all payoffs zero. Setting β to zero makes **any** matrix neutral.

The graph shows up to 20 independent paths; the fixation curve shows the exact prediction for every initial number of A. Results retain their original settings until you press Run again. Download the outcomes CSV and settings JSON to keep a record. Repeating identical settings with the same NumPy version reproduces the experiment; changing the number of runs changes random-number allocation.

## What happens at each step?

There are N individuals, each using A or B. Everyone interacts equally with all *other* individuals. There is no self-play. We use expected average payoffs, not randomly sampled encounters. One parent is selected in proportion to its fitness. Independently, one of the N original individuals is selected uniformly to die; its place is filled by the parent's offspring. The parent may be the individual replaced. The population size stays constant. Same-strategy replacements count as steps, even though the graph stays flat.

There is no mutation, spatial network, or learning. Once A disappears or occupies the whole population, the state is absorbing. This project covers the assignment's required two-strategy Moran model and selection strength extension. It does not claim to reproduce the optional published spite results.

## Mathematical convention and checks

For matrix `[[a,b],[c,d]]` and i individuals using A:

```text
π_A(i) = ((i−1)a + (N−i)b)/(N−1)
π_B(i) = (ic + (N−i−1)d)/(N−1)
f_A = exp(β π_A), f_B = exp(β π_B), β ≥ 0
T⁺(i) = [i f_A / (i f_A + (N−i) f_B)] × (N−i)/N
T⁻(i) = [(N−i) f_B / (i f_A + (N−i) f_B)] × i/N
T⁰(i) = 1 − T⁺(i) − T⁻(i)
```

Exponential fitness is strictly positive mathematically, including for negative payoffs. This convention differs from linear fitness `1−w+wπ`; selection strengths are not interchangeable. Adding a constant to every payoff changes nothing; scaling payoffs changes effective selection. Reproduction probabilities are computed in log space without constructing enormous fitness values.

Let `q₀=1` and `qₖ=∏ⱼ₌₁ᵏ(T⁻(j)/T⁺(j))`. The exact probability of eventual A fixation from i copies is:

```text
ρ_i = (Σₖ₌₀ⁱ⁻¹ qₖ) / (Σₖ₌₀ᴺ⁻¹ qₖ)
ρ_0 = 0, ρ_N = 1
```

The implementation sums log weights for stability. With neutral selection, `ρ_i=i/N`, so one mutant fixes with probability **1/N**. With constant relative fitness `r=f_A/f_B`, `ρ_i=(1−r^(−i))/(1−r^(−N))`, with neutral limit `i/N` at `r=1`.

The app accepts negative and positive payoffs, subject to finite-machine limits. It rejects states with `|β(π_A−π_B)|>500` rather than silently clipping fitness. Extremely small fixation probabilities may round to zero, and extreme selection can make simulated rare events unobservable at practical run counts. Interactive limits: N≤500, 10,000 runs, 100,000 steps, and at most 100 million proposed updates. Long-lived mixed populations can remain unresolved at that cap.

## Run the verification

After the setup above:
```sh
python -m pip install -r requirements-dev.txt
python -m pytest -v -s
```
On Windows use `.venv\Scripts\python` in place of `python`.

Tests check the neutral formula, constant relative-fitness formula, five games against an independently constructed absorbing Markov chain solved with SciPy, reproducibility, boundaries, invalid inputs, censoring, and Streamlit controls. Five seeded Monte Carlo experiments use 20,000 runs each. Their pass threshold is five theoretical standard errors (plus one count), deliberately wider than a 95% interval to avoid a test that fails about once in twenty just from chance. Tests print estimates, exact values, Monte Carlo standard errors, and 95% Wilson intervals.

`tests/test_egttools.py` is an additional specialist-package cross-check. Install `egttools` to run it. EGTtools' Fermi pairwise comparison has the same transition ratio `exp(−β(π_A−π_B))`, hence the same fixation probability as this exponential-fitness Moran model. Its event timings differ, so we compare **fixation only**, not trajectories or absorption times. See [EGTtools analytical methods](https://egttools.readthedocs.io/en/latest/tutorials/analytical_methods.html).

See [VALIDATION.md](VALIDATION.md) for the actual results from building this submission.

## Existing course tools inspected

The assignment and supplied Slack transcript were read on December 7, 2026. The transcript lists signaling, the repeated-game analyzer, and the course website as claimed; this is only a record of that supplied transcript, not a claim about all current student work.

- [Replicator explorer](https://github.com/rorysmead/phil2001-replicator): its README describes phase portraits, multiple deterministic dynamics, and assortment. This project instead follows finite random birth–death events and absorption probabilities.
- [Spatial explorer](https://github.com/rorysmead/phil2001-spatial): its README describes lattice neighborhoods, several update rules, and exports. This project has a well-mixed population and a specific birth–death rule.

Their repository documentation was inspected; attempts to open the public app entry pages through the web tool failed. No course-tool source code was copied. This was a scope review, not a full functional QA audit of those tools.

Assignment background: Nowak, Sasaki, Taylor & Fudenberg (2004), *Nature*, “Emergence of cooperation and evolutionary stability”; Smead & Forber (2013), *Evolution*; Forber & Smead (2014), *Journal of Philosophy*. These are background readings, not claims that this app reproduces every result in them.

## Publish your repository

See [GITHUB_UPLOAD.md](GITHUB_UPLOAD.md) for upload and optional Streamlit hosting instructions. GitHub hosts the code; Streamlit hosts the interactive Python app.

## Files and AI disclosure

- `app.py`: interface, plots, and downloads.
- `moran.py`: independent model, simulation, and exact fixation calculation.
- `tests/`: mathematical, statistical, specialist-package, and interface checks.
- `requirements*.txt`: installation dependencies.
- `.github/workflows/tests.yml`: tests on GitHub pushes and pull requests.
- `AI_DISCLOSURE.md`: how OpenAI ChatGPT/Codex assisted this work.

Review the model explanation and try the suggested experiment before submitting; you should be able to explain the conventions and the difference between an exact prediction and a finite sample.
