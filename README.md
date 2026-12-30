# neuroscience-data-analysis
independent mini-project exploring data analysis + visualization + reproducible research

## about
this repository documents my development of independent python programming and scientific data analysis skills. as an undergraduate neuroscience researcher, I am interested in applying computational methods to investigate questions about brain function and human behaviour.

## goals
-develop proficiency in python 

-learn to organize, process, and visualize hypothetical experimental data

-apply statistical methods to neuroscience-adjacent datasets

-build reproducible scientific analysis workflows for future projects

## current project: cognitive load and reaction time
this project uses a synthetic dataset simulating a repeated-measures experiment examining reaction times under low and high cognitive load. the analysis compares mean reaction times between both cognitive load conditions using a paired-samples t-test to assess within-participant differences. I started out with just 3 simulated participants to establish/assess my analysis script --> the current illustrated dataset now contains 68 simulated participants, each completing 3 trials per condition, for 408 trials total. the sample size can be changed with n_ptcps; the paired t-test needs at least 2 participants with usable trials in both conditions.

## dataset + preprocessing
synthetic data generated using Python and exported to csv

each trial includes a participant ID, trial number, cog-load condition, reaction time in ms, and response accuracy

the pipeline inspects data for missing values and reports response accuracy, flags reaction times outside a predefined validity window, excludes invalid reaction times and incorrect trials from the primary analysis, reports exclusions and retention rates, and checks that participants have retained observations in both conditions before paired comparisons

## analysis
the following analyses were performed using pandas, NumPy, and SciPy:

-trial-level data generation + csv export

-data loading, filtering, and descriptive statistic presentation

-aggregation of participant-level data + within-participant comparisons

-standard deviation + standard error calculations

-paired-samples t-testing

-manual verification of stats against SciPy implementation

-Cohen's d effect size + 95% CI limits

## visualization
a paired-line plot illustrating each participants' mean reaction times (in ms) across the two cognitive-load conditions + a bar graph illustrating the average of all participant means in each condition were generated using Matplotlib

averaging all retained trials gives a difference of 172.74 ms. participants with more correct trials contribute more to that calculation. for the paired analysis, I calculated each participant’s high-load mean minus their low-load mean, then averaged those differences; this gives everyone equal weight and yields 173.02 ms.

the two-sided paired-samples test gave t(66) = 28.76, p < .001, with Cohen’s d<sub>z</sub> = 3.51. the script checks the manually calculated t statistic and p value against SciPy. the 95% confidence interval above describes the mean paired difference.

![Paired RT plot](figures/paired_rt_plot.png)
![Cognitive load bar plot](figures/cognitive_load_bar_plot.png)

results are purely illustrative! the concluded effect was intentionally built into the code to simulate the analyses that would be required for a statistically significant dataset!

## tools and libraries
-Python

-pandas

-NumPy

-SciPy

-Matplotlib

## data + academic integrity
this project uses independently developed code and synthetic datasets (no confidential research data from my, or other, thesis projects).

## status
[complete (updated)]

introduced larger dataset iterations + additional visualization methods

## running the project

install required libraries:

  python3 -m pip install -r requirements.txt

run scripts in this order:

1. `python3 src/generate_data.py`
2. `python3 src/analyze_rt.py`

1 = generate synthetic dataset and saves to `data/synthetic_trials.csv`, 2 = do statistical analyses + save plots in `figures/`
