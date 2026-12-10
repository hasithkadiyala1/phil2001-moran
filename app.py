import json
import numpy as np
import pandas as pd
import streamlit as st
from moran import Moran, PRESETS

st.set_page_config(page_title='Evolution & Chance', page_icon='🧬', layout='wide')
st.title('Evolution & Chance')
st.caption('PHIL 2001 · Project #4 · Small Populations and Chance')
st.write('Can a better strategy disappear by chance? Follow two strategies through a finite population, one birth and one death at a time.')
with st.sidebar:
    st.header('Set up your experiment')
    preset = st.selectbox('Game', list(PRESETS) + ['Custom'])
    n = st.number_input('Population size N', 2, 500, 20)
    initial = st.number_input('Initial number of A', 0, int(n), min(1, int(n)))
    beta = st.number_input('Selection strength β', 0.0, 10.0, 0.5, 0.1)
    seed = st.number_input('Random seed', 0, 2**32-1, 42)
    runs = st.number_input('Independent runs', 1, 10000, 1000)
    max_steps = st.number_input('Maximum birth–death steps per run', 0, 100000, 10000, 1000)
    if runs == 1:
        keep = 1
        st.caption('One run selected: graphing its single path.')
    else:
        keep = st.slider('Paths to graph', 1, min(20, int(runs)), min(5, int(runs)))
    fraction = st.checkbox('Graph proportions', value=True)

st.subheader('Payoffs to the row player')
st.caption('Rows are your strategy; columns are your opponent. A symmetric two-strategy game needs four numbers. Negative payoffs are allowed. No individual plays itself.')
values = PRESETS.get(preset, [[1, 0], [0, 1]])
cols = st.columns(4)
labels = ['A against A', 'A against B', 'B against A', 'B against B']
entries = [col.number_input(label, value=float(value), key=f'{preset}-{label}') for col, label, value in zip(cols, labels, np.array(values).ravel())]
try:
    model = Moran(int(n), np.array(entries).reshape(2, 2), beta)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
exact = model.fixation(int(initial))
a, b = st.columns(2)
a.metric('Exact probability A takes over', f'{exact:.4%}')
b.metric('Neutral benchmark (initial A / N)', f'{initial/n:.4%}')
st.info('β = 0 switches selection off. Fitness is exp(β × average payoff), so negative payoffs still give positive fitness. There is no mutation; all-A and all-B are permanent outcomes.')
if st.button('Run experiment', type='primary'):
    if runs * max_steps > 100_000_000:
        st.error('Reduce runs or step limit: this interactive app permits at most 100 million proposed updates.')
    else:
        with st.spinner('Simulating births and deaths…'):
            result = model.simulate(int(initial), int(runs), int(max_steps), int(seed), int(keep))
        st.session_state['experiment'] = (result, dict(N=int(n), initial=int(initial), beta=beta, matrix=model.matrix.tolist(), seed=int(seed), runs=int(runs), max_steps=int(max_steps), keep=int(keep)), exact)
if 'experiment' in st.session_state:
    result, config, theory = st.session_state['experiment']
    st.subheader('Last completed experiment')
    st.caption('Results retain the settings below. Press Run experiment to apply changed controls.')
    st.json(config, expanded=False)
    fixed, extinct, pending = result.counts
    st.write(f'**{fixed} A fixations · {extinct} A extinctions · {pending} unfinished runs**')
    low, high = result.interval
    if pending:
        lo, hi = result.bounds
        st.warning(f'Unfinished runs are not counted as extinctions. Eventual sample fixation lies between {lo:.2%} and {hi:.2%}. Increase the step limit for a resolved estimate.')
        st.write(f'95% uncertainty envelope including unfinished outcomes: {low:.2%}–{high:.2%}.')
    else:
        st.metric('Simulated A fixation probability', f'{fixed/config["runs"]:.2%}')
        st.write(f'95% Wilson confidence interval: {low:.2%}–{high:.2%}. Exact probability: {theory:.4%}.')
    paths = pd.DataFrame(result.paths / (result.n if fraction else 1), columns=[f'Run {i+1}' for i in range(config['keep'])])
    paths.index.name = 'Birth–death step'
    st.line_chart(paths, x_label='Birth–death step', y_label='Proportion A' if fraction else 'Number of A')
    st.caption('Paths remain flat after absorption. Flat segments before absorption include births and deaths of the same strategy.')
    curve = Moran(config['N'], config['matrix'], config['beta'])
    st.line_chart(pd.DataFrame({'Exact fixation': [curve.fixation(i) for i in range(result.n+1)], 'Neutral': np.arange(result.n+1)/result.n}), x_label='Initial number of A', y_label='Fixation probability')
    st.download_button('Download outcomes CSV', pd.DataFrame({'final_A':result.final, 'steps':result.steps, 'outcome':np.where(result.final == result.n, 'A fixation', np.where(result.final == 0, 'A extinction', 'unfinished'))}).to_csv(index=False), 'moran-outcomes.csv', 'text/csv')
    st.download_button('Download reproducible settings', json.dumps(config, indent=2), 'moran-settings.json', 'application/json')
with st.expander('How to interpret this experiment'):
    st.markdown('A is cooperate in Prisoner’s Dilemma, stag in Stag Hunt, and hawk in Hawk–Dove. Try Neutral with N = 20 and one A: the exact answer is 5%. Change the seed to see chance at work. More runs reduce sampling uncertainty; a longer step limit reduces unfinished runs. A confidence interval need not contain the exact answer in every experiment. This model has no spatial structure, mutation, or learning.')
