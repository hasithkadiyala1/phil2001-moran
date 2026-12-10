from pathlib import Path
from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / 'app.py')

def test_interface():
    at = AppTest.from_file(APP, default_timeout=30).run()
    assert not at.exception
    assert at.title[0].value == 'Evolution & Chance'
    at.button[0].click().run()
    assert not at.exception
    assert 'experiment' in at.session_state
    assert at.session_state['experiment'][0].counts[2] == 0
    for game in ["Prisoner's Dilemma", 'Stag Hunt', 'Hawk-Dove', 'Custom']:
        at.selectbox[0].select(game).run()
        next(w for w in at.number_input if w.label == 'Independent runs').set_value(50).run()
        at.button[0].click().run()
        assert not at.exception
    # Force censoring, then ensure the UI explains it.
    next(w for w in at.number_input if w.label == 'Maximum birth–death steps per run').set_value(0).run()
    at.button[0].click().run()
    assert not at.exception
    assert any('Unfinished' in w.value for w in at.warning)

def test_single_run_and_population_boundaries():
    at = AppTest.from_file(APP, default_timeout=30).run()
    next(w for w in at.number_input if w.label == 'Independent runs').set_value(1).run()
    assert not at.exception
    at.button[0].click().run()
    assert not at.exception
    assert len(at.session_state['experiment'][0].final) == 1
    next(w for w in at.number_input if w.label == 'Population size N').set_value(2).run()
    for initial in [0, 2]:
        next(w for w in at.number_input if w.label == 'Initial number of A').set_value(initial).run()
        at.button[0].click().run()
        assert not at.exception
        assert at.session_state['experiment'][0].final[0] == initial

def test_custom_payoffs_limits_and_session_isolation():
    at = AppTest.from_file(APP, default_timeout=30).run()
    at.selectbox[0].select('Custom').run()
    next(w for w in at.number_input if w.label == 'A against A').set_value(-2.5).run()
    next(w for w in at.number_input if w.label == 'A against B').set_value(1.25).run()
    next(w for w in at.number_input if w.label == 'Independent runs').set_value(50).run()
    at.button[0].click().run()
    assert not at.exception
    assert at.session_state['experiment'][1]['matrix'][0] == [-2.5, 1.25]
    other = AppTest.from_file(APP, default_timeout=30).run()
    assert 'experiment' not in other.session_state
    next(w for w in at.number_input if w.label == 'Independent runs').set_value(10000).run()
    next(w for w in at.number_input if w.label == 'Maximum birth–death steps per run').set_value(100000).run()
    at.button[0].click().run()
    assert any('100 million' in error.value for error in at.error)
    assert not at.exception
