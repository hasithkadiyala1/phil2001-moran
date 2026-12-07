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
