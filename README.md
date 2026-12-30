# Cognitive load and reaction time

for my first Python project, i wanted to practise building a typical behavioural neuroscience workflow, from cleaning trial data to comparing responses across conditions.

the idea came from the analysis script i use for my honours thesis on cognitive load and spatial working memory. i wrote a simpler example in Python to compare reaction times for a synthetic sample of participants performing an interactive task under low and high cognitive load. all data are simulated, and the project contains no thesis code.

## simulated task

each simulated participant completes three trials under low cognitive load and three under high cognitive load. the [data generator](src/generate_data.py) saves one row per trial with the participant ID, trial number, condition, reaction time (ms) and response accuracy.

i started with 3 simulated participants to test the script, then increased the sample to 68.

## analysis workflow

1. **Check data quality.** looks for missing values, summarizes accuracy by condition and flags reaction times outside 200 - 1,000 ms.
2. **Filter trials.** keeps correct responses within that window and counts how many trials remain for each participant in each condition.
3. **Calculate participant means.** includes participants with at least one usable trial in both conditions. calculates each person’s mean reaction time under low and high load.
4. **Compare conditions.** subtracts each participant’s low-load mean from their high-load mean. runs a paired-samples *t*-test and calculate Cohen’s *d*<sub>z</sub> and a 95% confidence interval for the mean difference.
5. **Visualize the results.** plots individual changes and summarizes the group means for each condition.

## example output

of 408 simulated trials, 48 had incorrect responses. One participant had no correct high-load trials, so i excluded their three remaining low-load trials from the paired comparison. That left **357 trials from 67 participants**.

![Paired reaction times under low and high cognitive load](figures/paired_rt_plot.png)

each grey line connects one participant’s two means. the pink line shows the group average. the [bar plot](figures/cognitive_load_bar_plot.png) shows the same group means with error bars of ±1 standard error.

the mean within-participant difference across conditions was 173.02 ms (95% CI 161.00-185.03 ms). i intentionally programmed slower responses into the high-load condition, so this result illustrates how the analysis works. estimating the effect in real participants would require experimental data.

## running the project

install the [dependencies](requirements.txt) and run both scripts in order from the repository folder. the first script generates [the trial data](data/synthetic_trials.csv) using a fixed random seed. the [analysis script](src/analyze_rt.py) prints the results and saves both plots in `figures/`.

**macOS / Linux**

```bash
python3 -m pip install -r requirements.txt
python3 src/generate_data.py
python3 src/analyze_rt.py
```

**Windows (PowerShell)**

```powershell
py -m pip install -r requirements.txt
py src/generate_data.py
py src/analyze_rt.py
```
