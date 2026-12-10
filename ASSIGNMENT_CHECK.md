# Project #4 assignment cross-check — December 9, 2026

Checked against the newly supplied PHIL 2001 Coding Projects handout and the user's request for Project #4 only.

| Requirement | Implementation and evidence | Status |
|---|---|---|
| Python, independently written model | `moran.py`; NumPy supplies randomness, not a prebuilt evolution simulator | Implemented |
| Moran birth–death, two strategies, N individuals | Fitness-weighted reproduction, independent uniform replacement, expected well-mixed payoffs without self-play | Implemented |
| Any 2×2 game | Four custom finite payoff entries, including negatives; symmetric single-population convention documented | Implemented within documented floating-point and interface limits |
| Estimate a single mutant taking over | Initial A defaults to one; multiple runs, exact comparison, CSV export | Implemented |
| Neutral result 1/N | Tests N=2,10,20,100, all initial counts; seeded neutral Monte Carlo | Passed |
| Exact result under selection | Log-space general product/sum formula, constant-fitness formula, independent SciPy absorbing-chain solve, EGTtools Python analytical cross-check | Passed |
| Reproducible runs | Explicit seed and downloadable settings; reproducibility regression | Passed for identical settings and installed numerical environment |
| Explain uncertainty | Wilson intervals; unresolved trajectories reported rather than discarded | Implemented; intervals are approximate and not guaranteed coverage in every sample |
| README for noncoders | Setup, first experiment, meaning of controls, model conventions, limits, file guide | Included |
| AI disclosure | `AI_DISCLOSURE.md` | Included |
| Inspect existing course tools | Replicator/spatial repository documentation reviewed; scope comparison recorded in README | Completed documentation review; no full QA audit claimed |
| Specialist package check | 12 EGTtools StochDynamics fixation comparisons; independent SciPy checks | Passed locally; EGTtools remains optional in normal installation |
| Selection strength extension | β control, exponential fitness always positive mathematically | Included |
| Mutation, three strategies, published spite results | Listed under Later in the assignment | Optional and not implemented; no reproduction claim |
| Public class access | Streamlit app can be hosted from the public GitHub repository with `app.py` and `requirements.txt`; no secrets required | Hosting and signed-out access must be verified separately |

## Interpretation and remaining limits

41 tests passed on December 9, including new interface regressions. Expanded checking identified and fixed a genuine single-run slider bug that the original tests missed. This is evidence of correctness, not a promise of zero possible defects or a guaranteed grade.

The model is a well-mixed symmetric game with two strategies, not a general two-population asymmetric game. Exponential fitness is an explicit modeling convention; it need not numerically reproduce formulas for linear fitness at the same selection-strength parameter. Extremely small probabilities may underflow, and strong selection or coexistence can require impractically long simulations. The interface rejects extreme payoff/selection combinations and caps work to keep classroom use practical.

Streamlit delivers browser access but executes Python on a server. The handout describes the existing tools as running Python in the browser; it does not explicitly require that architecture for every new project. If the instructor intends client-side Python as a strict hosting requirement, confirm this distinction before submission. This app needs a running local or hosted Streamlit server; GitHub Pages alone cannot execute it.

Multiple browser sessions have independent experiment state (verified by an interface test). This is not a class-size load test, and free hosting capacity/availability cannot be guaranteed. Hosting must be tested with a public, signed-out visitor before claiming that classmates can use the live deployment.
