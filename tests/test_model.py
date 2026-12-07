import numpy as np
import pytest
from scipy.linalg import solve
from moran import Moran, PRESETS, wilson

@pytest.mark.parametrize('n', [2, 10, 20, 100])
def test_neutral(n):
    m = Moran(n, [[3, -2], [8, 1]], 0)
    for i in range(n+1):
        assert m.fixation(i) == pytest.approx(i/n)
    assert m.fixation() == pytest.approx(1/n)

@pytest.mark.parametrize('r', [0.5, 1.01, 1.5, 3.0])
def test_constant_selection(r):
    n = 20
    m = Moran(n, [[np.log(r)]*2, [0, 0]])
    for i in range(1, n):
        assert m.fixation(i) == pytest.approx((1-r**(-i))/(1-r**(-n)))

@pytest.mark.parametrize('matrix', list(PRESETS.values()) + [[[-4, 2], [3, -1]]])
def test_independent_absorbing_chain(matrix):
    n, beta = 12, 0.3
    m = Moran(n, matrix, beta)
    # Independent construction from individual fitness, then solve h = P h.
    q, rhs = np.zeros((n-1, n-1)), np.zeros(n-1)
    a,b,c,d = np.array(matrix).ravel()
    for i in range(1, n):
        fa = np.exp(beta*((i-1)*a+(n-i)*b)/(n-1))
        fb = np.exp(beta*(i*c+(n-i-1)*d)/(n-1))
        up = i*fa/(i*fa+(n-i)*fb)*(n-i)/n
        down = (n-i)*fb/(i*fa+(n-i)*fb)*i/n
        assert m.up[i] == pytest.approx(up)
        assert m.down[i] == pytest.approx(down)
        q[i-1,i-1] = 1-up-down
        if i > 1: q[i-1,i-2] = down
        if i < n-1: q[i-1,i] = up
        else: rhs[i-1] = up
    expected = solve(np.eye(n-1)-q, rhs)
    np.testing.assert_allclose([m.fixation(i) for i in range(1,n)], expected, atol=1e-12)

@pytest.mark.parametrize('matrix,beta,seed', [(PRESETS['Neutral'],0,2026), ([[1,1],[0,0]],0.4,2027), (PRESETS["Prisoner's Dilemma"],0.2,2028), (PRESETS['Stag Hunt'],0.2,2029), (PRESETS['Hawk-Dove'],0.3,2030)])
def test_monte_carlo(matrix, beta, seed):
    m = Moran(10, matrix, beta)
    r = m.simulate(runs=20000, max_steps=20000, seed=seed, keep=0)
    fixed, extinct, pending = r.counts
    assert pending == 0
    exact = m.fixation()
    se = np.sqrt(exact*(1-exact)/20000)
    estimate = fixed/20000
    # Five standard errors: avoids flaky 95%-coverage pass/fail tests.
    assert abs(estimate-exact) <= 5*se + 1/20000
    print(f' seed={seed}, estimate={estimate:.6f}, exact={exact:.6f}, SE={se:.6f}, Wilson95={r.interval}, unresolved={pending}')

def test_reproducibility_paths_and_boundaries():
    m = Moran(15, PRESETS['Hawk-Dove'], 0.3)
    a = m.simulate(4, 100, 5000, 11, 4)
    b = m.simulate(4, 100, 5000, 11, 4)
    np.testing.assert_array_equal(a.final,b.final)
    np.testing.assert_array_equal(a.paths,b.paths)
    assert np.max(np.abs(np.diff(a.paths,axis=0))) <= 1
    assert ((a.paths >= 0) & (a.paths <= 15)).all()
    for i in [0,15]:
        r = m.simulate(i, 10, 100, 11, 1)
        assert (r.final == i).all() and (r.steps == 0).all()

def test_censoring_and_intervals():
    r = Moran(10, PRESETS['Neutral']).simulate(runs=100,max_steps=0)
    assert r.counts == (0,0,100)
    assert r.bounds == (0,1)
    assert r.interval == pytest.approx((0,1))
    assert wilson(50,100) == pytest.approx((0.40383153,0.59616847))

@pytest.mark.parametrize('args', [(1,[[0,0],[0,0]],1),(10,[[1,2]],1),(10,[[np.nan,0],[0,0]],1),(10,[[0,0],[0,0]],-1),(10,[[1000,1000],[0,0]],1)])
def test_invalid(args):
    with pytest.raises(ValueError): Moran(*args)

def test_extreme_and_shift_invariance():
    m = Moran(100, [[-100,-100],[0,0]])
    assert np.isfinite(m.fixation())
    a = Moran(20, [[1,2],[3,4]],0.5)
    b = Moran(20, [[-9,-8],[-7,-6]],0.5)
    assert a.fixation() == pytest.approx(b.fixation())
    np.testing.assert_allclose(a.up,b.up)
