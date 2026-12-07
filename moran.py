"""Independent, well-mixed Moran birth-death model; no self-interaction or mutation."""
from dataclasses import dataclass
import numpy as np

PRESETS = {
    'Neutral': [[0, 0], [0, 0]],
    "Prisoner's Dilemma": [[3, 0], [5, 1]],
    'Stag Hunt': [[4, 0], [3, 3]],
    'Hawk-Dove': [[-1, 2], [0, 1]],
}


def integer(value, name, low, high=None):
    if isinstance(value, bool) or not isinstance(value, (int, np.integer)) or value < low or (high is not None and value > high):
        raise ValueError(f'{name} must be an integer from {low}' + (f' to {high}' if high is not None else ''))
    return int(value)


class Moran:
    def __init__(self, n, matrix, beta=1.0):
        self.n = integer(n, 'Population', 2)
        self.matrix = np.array(matrix, dtype=float, copy=True)
        if self.matrix.shape != (2, 2) or not np.isfinite(self.matrix).all():
            raise ValueError('Enter a finite 2 × 2 payoff matrix.')
        self.beta = float(beta)
        if not np.isfinite(self.beta) or self.beta < 0:
            raise ValueError('Selection strength must be finite and nonnegative.')
        i = np.arange(1, n, dtype=float)
        a, b, c, d = self.matrix.ravel()
        # Weighted averages avoid overflow from multiplying a large payoff by N.
        pa = ((i - 1) / (n - 1)) * a + ((n - i) / (n - 1)) * b
        pb = (i / (n - 1)) * c + ((n - i - 1) / (n - 1)) * d
        with np.errstate(over='ignore', invalid='ignore'):
            delta = self.beta * (pa - pb) if self.beta else np.zeros(n - 1)
        if not np.isfinite(delta).all() or np.max(np.abs(delta)) > 500:
            raise ValueError('Payoff difference × selection is too extreme for reliable floating-point simulation; reduce its magnitude (limit 500).')
        self.log_ratio = -delta  # log(T_minus / T_plus) = log(f_B / f_A)
        odds = np.log(i) - np.log(n - i) + delta
        p_a = np.exp(-np.logaddexp(0, -odds))
        p_b = np.exp(-np.logaddexp(0, odds))
        self.up = np.r_[0., p_a * (n - i) / n, 0.]
        self.down = np.r_[0., p_b * i / n, 0.]

    def fixation(self, initial=1):
        """Exact birth-death product/sum formula, evaluated in log space."""
        initial = integer(initial, 'Initial A', 0, self.n)
        if initial == 0:
            return 0.0
        log_weights = np.r_[0., np.cumsum(self.log_ratio)]
        return float(np.exp(np.logaddexp.reduce(log_weights[:initial]) - np.logaddexp.reduce(log_weights)))

    def simulate(self, initial=1, runs=1000, max_steps=10000, seed=42, keep=5):
        initial = integer(initial, 'Initial A', 0, self.n)
        runs = integer(runs, 'Runs', 1)
        max_steps = integer(max_steps, 'Step limit', 0)
        keep = integer(keep, 'Saved paths', 0, runs)
        seed = integer(seed, 'Seed', 0)
        rng = np.random.default_rng(seed)
        states = np.full(runs, initial, dtype=int)
        durations = np.zeros(runs, dtype=int)
        paths = [states[:keep].copy()]
        for _ in range(max_steps):
            active = np.flatnonzero((states > 0) & (states < self.n))
            if not active.size:
                break
            old = states[active]
            u = rng.random(active.size)
            states[active] += (u < self.up[old]).astype(int) - (u >= 1 - self.down[old]).astype(int)
            durations[active] += 1
            if keep:
                paths.append(states[:keep].copy())
        return Result(states, durations, np.asarray(paths), self.n)


@dataclass
class Result:
    final: np.ndarray
    steps: np.ndarray
    paths: np.ndarray
    n: int

    @property
    def counts(self):
        return int(np.sum(self.final == self.n)), int(np.sum(self.final == 0)), int(np.sum((self.final > 0) & (self.final < self.n)))

    @property
    def bounds(self):
        fixed, _, pending = self.counts
        return fixed / len(self.final), (fixed + pending) / len(self.final)

    @property
    def interval(self):
        """Conservative 95% Wilson envelope if some outcomes are censored."""
        fixed, _, pending = self.counts
        return wilson(fixed, len(self.final))[0], wilson(fixed + pending, len(self.final))[1]


def wilson(successes, trials, z=1.959963984540054):
    trials = integer(trials, 'Trials', 1)
    successes = integer(successes, 'Successes', 0, trials)
    p = successes / trials
    denominator = 1 + z * z / trials
    center = (p + z * z / (2 * trials)) / denominator
    radius = z * np.sqrt(p * (1 - p) / trials + z * z / (4 * trials ** 2)) / denominator
    return max(0., center - radius), min(1., center + radius)
