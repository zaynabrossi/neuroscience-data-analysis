from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

project_folder = Path(__file__).resolve().parent.parent
csv_file = project_folder/"data"/"synthetic_trials.csv"

figures_folder = project_folder/"figures"
figures_folder.mkdir(parents=True, exist_ok=True)
figure_file = figures_folder/"paired_rt_plot.png"
bar_figure_file = figures_folder/"cognitive_load_bar_plot.png"

# Load synthetic data        
df = pd.read_csv(csv_file)

# Inspect + report data quality
print("\n=== DATA QUALITY + PREPROCESSING ===")
print("\nNumber of missing values per column:")
print("-"*35)
print(df.isna().sum())

incorrect_trials = df[df["correct"]==0]
print("\nNumber of incorrect trials:", len(incorrect_trials))

correct_trials = df[df["correct"]==1]
print("Number of correct trials:", len(correct_trials))

total_trials = len(df)
n_correct = len(correct_trials)

accuracy_percentage = (n_correct / total_trials)*100
print("Accuracy:", round(accuracy_percentage,2), "%")

mean_correct_rt = correct_trials["rt_ms"].mean()
print("Raw mean RT on correct trials:", round(mean_correct_rt, 2), "ms")

fast_trials = df[df["rt_ms"] < 200]
print("Number of unusually fast trials:", len(fast_trials))

slow_trials = df[df["rt_ms"] > 1000]
print("Number of unusually slow trials:", len(slow_trials))

# Preprocess trials
working_df = df.copy()

working_df["valid_rt"] = (
    (working_df["rt_ms"] >=200) &
    (working_df["rt_ms"] <=1000)
)

clean_df = working_df[working_df["valid_rt"] == True].copy()

analysis_df = working_df[
    (working_df["valid_rt"]==True) &
    (working_df["correct"]==1)
].copy()
print("Trials retained for analysis:", len(analysis_df))


# Summarize preprocessing quality
valid_trials_by_condition = working_df.groupby("condition")["valid_rt"].sum()
print("\nValid RT trials by condition:")
print((valid_trials_by_condition).to_string())

invalid_trials_by_condition = working_df.groupby("condition")["valid_rt"].apply(
    lambda x: (~x).sum())
print("\nInvalid RT trials by condition:")
print((invalid_trials_by_condition).to_string())

valid_trials_by_participant = working_df.groupby("participant_id")["valid_rt"].sum()
print("\nValid RT trials by participant:")
print((valid_trials_by_participant).to_string())

valid_trials_by_participant_x_condition= working_df.groupby(
    ["participant_id", "condition"]
)["valid_rt"].sum()
print("\nValid RT trials by participant and condition:")
print((valid_trials_by_participant_x_condition).to_string())

mean_rt_by_ptcp_x_cond = clean_df.groupby(
    ["participant_id", "condition"]
)["rt_ms"].mean()
print("\nMean RT by participant x condition:")
print(round(mean_rt_by_ptcp_x_cond,2), "ms")


# Report exclusions for transparency
print("\n=== REPORTED EXCLUSIONS ===")

n_original= len(working_df)
n_analysis = len(analysis_df)
n_removed = n_original - n_analysis
retention_rate = (n_analysis/n_original)*100
print("\nOG trials:", n_original)
print("Trials retained:", n_analysis)
print("Trials removed:", n_removed)
print("Retention rate:", round(retention_rate,2), "%")

double_exclusions = working_df[
    (working_df["valid_rt"]==False)&
    (working_df["correct"]==0)
]
print("Trials failing both criteria:", len(double_exclusions))

n_invalid_rt = len(working_df) - working_df["valid_rt"].sum()
n_incorrect = len(working_df[working_df["correct"]==0])
n_overlap = len(double_exclusions)
calculated_exclusions = (n_invalid_rt + n_incorrect) - n_overlap
print("Calculated exclusions:", calculated_exclusions)
print("Actual exclusions:", n_removed)

assert calculated_exclusions == n_removed #double-checking measure

# Check ptcp eligibility
trials_per_group = analysis_df.groupby(
    ["participant_id", "condition"]
).size()

trial_count_table = trials_per_group.unstack().reindex(
index=df["participant_id"].unique(),
    columns=["low", "high"]
)

missing_conditions = trial_count_table.isna().sum()

missing_per_ptcp= trial_count_table.isna().sum(axis=1)
eligible_ptcps = missing_per_ptcp[
    missing_per_ptcp == 0
]

eligible_ids = eligible_ptcps.index

paired_df = analysis_df[
    analysis_df["participant_id"].isin(eligible_ids)
].copy()
print("Trials from eligible participants:", len(paired_df))

print("\n=== PARTICIPANT-LEVEL SUMMARY ===")

print("\nTrials per participant and condition:")
print(trial_count_table.to_string())

print("\nNumber of eligible participants:", len(eligible_ids))
print("Trials from eligible participants:", len(paired_df))

# Calculate ptcp-level cog-load effects
paired_means = paired_df.groupby(
    ["participant_id", "condition"]
)["rt_ms"].mean()

wide_paired_means = paired_means.unstack()

paired_differences = wide_paired_means["high"] - wide_paired_means["low"]
print("\nParticipant-level RT differences:")
print((paired_differences).to_string())

print("\nMean RT by participant and condition in ms:")
print(wide_paired_means.round(2).to_string())

print("\nWithin-participant RT differences (high - low, ms):")
print(paired_differences.round(2).to_string())
                                       
# Calculate + display descriptive stats
mean_rt = paired_df["rt_ms"].mean()
print("Overall mean RT:", round(mean_rt,2), "ms")

high_trials = paired_df[paired_df["condition"] == "high"]
mean_high_rt = high_trials["rt_ms"].mean()
print("Mean high-load RT:", (round(mean_high_rt,2)), "ms")

low_trials = paired_df[paired_df["condition"] == "low"]
mean_low_rt = low_trials["rt_ms"].mean()
print("Mean low-load RT:", round(mean_low_rt,2), "ms")

overall_rt_difference = mean_high_rt - mean_low_rt
print("\nOverall RT difference:", round(overall_rt_difference,2), "ms")
if overall_rt_difference > 0:
    print("High cog load produced slower responses.")
elif overall_rt_difference < 0:
    print("High cog load produced faster responses.")
else:
    print("No diff in mean reaction time.")

mean_accuracy_by_condition = df.groupby("condition")["correct"].mean()
print("\nAccuracy by condition:")
print((mean_accuracy_by_condition*100).round(2).to_string())


# Calculate within-participant load effects
print("\n=== DESCRIPTIVE STATS ===")

mean_load_effect = paired_differences.mean()
print("\nMean within-participant load effect:", round(mean_load_effect,2), "ms")

sd_load_effect = paired_differences.std()
print("SD of load effects:", round(sd_load_effect,2), "ms")

sem_load_effect = sd_load_effect / np.sqrt(len(paired_differences))
print("SEM of load effects:", round(sem_load_effect,2), "ms")

# Manually calculate paired t-test stats
t_statistic = mean_load_effect / sem_load_effect 
print("t-statistic:", round(t_statistic, 2))

degrees_freedom = len(paired_differences) - 1
print("Degrees of freedom:", degrees_freedom)
#manual calculations for verification/learning

p_value = 2*stats.t.sf(abs(t_statistic), degrees_freedom)
print("p-value:", p_value)

# Perform paired-samples t-test using SciPy
paired_t_result = stats.ttest_rel(
    wide_paired_means["high"],
    wide_paired_means["low"]
)

#verifications
assert np.isclose(t_statistic,paired_t_result.statistic)
assert np.isclose(p_value,paired_t_result.pvalue)

print("\nPreprocessed paired t-test:")
print("-"*27)
print("t-statistic:", round(paired_t_result.statistic,3))
print(f"p-value: {paired_t_result.pvalue:.3e}")
print("Degrees of freedom:", paired_t_result.df)
print("Number of participants:", len(wide_paired_means))
print("Mean cog-load effect:", round(paired_differences.mean(),2), "ms")

# Calculate effect size + 95% CI
cohens_dz= mean_load_effect / sd_load_effect
print("Cohen's dz:", round(cohens_dz,3))

t_critical = stats.t.ppf(0.975, degrees_freedom)
ci_lower = mean_load_effect - (t_critical)*sem_load_effect
ci_upper = mean_load_effect + (t_critical)*sem_load_effect
print("95% CI:", round(ci_lower,2), "to", round(ci_upper,2), "ms")

# Calculate ptcp-weighted condition means and SEMs for visualization
group_mean_low = wide_paired_means["low"].mean()
group_mean_high = wide_paired_means["high"].mean()
print("\n=== Bar values and SEMs ===")
print("Group mean low-load RT:", round(group_mean_low, 2))
print("Group mean high-load RT:", round(group_mean_high, 2))

sem_low = wide_paired_means["low"].sem()
sem_high = wide_paired_means["high"].sem()
print("Low-load SEM", round(sem_low,2))
print("High-load SEM", round(sem_high,2))

# Visualize + save results
plt.figure(figsize=(7,5))
for participant in wide_paired_means.index:
    plt.plot(
        ["Low", "High"],
        [wide_paired_means.loc[participant, "low"],
         wide_paired_means.loc[participant, "high"],
        ],
        alpha=0.3,
        color="gray",
        marker="o",
        linewidth=1,
        markersize=3
    )
plt.plot(
    ["Low","High"],
    [group_mean_low, group_mean_high],
    color="#f06291",
    marker="o",
    linewidth=3,
    markersize=8,
    label="Group mean"
)#superimpose group means

plt.title("Within-participant changes in reaction time")
plt.xlabel("Cognitive load condition")
plt.ylabel("Mean reaction time (ms)")
plt.legend()
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig(figure_file, dpi=300)
print("\n=== VISUALIZATION 1 ===")
print("Paired RT plot saved to:", figure_file)
plt.close()

# Visualize group-level cog load effect + save results
plt.figure(figsize=(7,5))

plt.bar( 
    ["Low", "High"],
    [group_mean_low, group_mean_high],
    color=["#e18aaa", "#f06291"],
    width=0.25,
    yerr=[sem_low, sem_high],
    capsize=3
)

plt.xlabel("Cognitive Load Condition")
plt.ylabel("Average reaction time (ms)")
plt.title("Mean reaction time by cognitive load")
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig(bar_figure_file, dpi=300, bbox_inches="tight")
print("\n=== VISUALIZATION 2 ===")
print("Cognitive load bar plot saved to:", bar_figure_file)
plt.close()
