import os
import pandas as pd
import matplotlib.pyplot as plt

RESULTS_DIR = "results"
FIGURES_DIR = "figures"

os.makedirs(FIGURES_DIR, exist_ok=True)


# ==========================================
# 1. PROCESS IMPACT RANKING
# ==========================================

impact = pd.read_csv(
    os.path.join(
        RESULTS_DIR,
        "process_impact_summary.csv"
    )
)

impact = impact.sort_values(
    "high_deviations",
    ascending=True
)

plt.figure(figsize=(10, 6))

plt.barh(
    impact["condition"],
    impact["high_deviations"]
)

plt.xlabel("Number of High Deviations")
plt.ylabel("Process Condition")
plt.title("BioFlow Process Impact Ranking")

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURES_DIR,
        "process_impact_ranking.png"
    ),
    dpi=300
)

plt.close()


# ==========================================
# 2. VCC COMPARISON
# ==========================================

comparison = pd.read_csv(
    os.path.join(
        RESULTS_DIR,
        "reference_comparison.csv"
    )
)

vcc = comparison.groupby(
    "condition"
).agg(
    experiment_vcc=(
        "final_vcc_experiment",
        "mean"
    ),
    reference_vcc=(
        "final_vcc_reference",
        "mean"
    )
).reset_index()

plt.figure(figsize=(10, 6))

x = range(len(vcc))

plt.bar(
    [i - 0.2 for i in x],
    vcc["reference_vcc"],
    width=0.4,
    label="Reference"
)

plt.bar(
    [i + 0.2 for i in x],
    vcc["experiment_vcc"],
    width=0.4,
    label="Experiment"
)

plt.xticks(
    list(x),
    vcc["condition"],
    rotation=45,
    ha="right"
)

plt.ylabel("Final VCC")
plt.title("Final VCC: Experimental Conditions vs Reference")
plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURES_DIR,
        "vcc_reference_comparison.png"
    ),
    dpi=300
)

plt.close()


# ==========================================
# 3. IgG COMPARISON
# ==========================================

igg = comparison.groupby(
    "condition"
).agg(
    experiment_igg=(
        "final_igg_experiment",
        "mean"
    ),
    reference_igg=(
        "final_igg_reference",
        "mean"
    )
).reset_index()

plt.figure(figsize=(10, 6))

x = range(len(igg))

plt.bar(
    [i - 0.2 for i in x],
    igg["reference_igg"],
    width=0.4,
    label="Reference"
)

plt.bar(
    [i + 0.2 for i in x],
    igg["experiment_igg"],
    width=0.4,
    label="Experiment"
)

plt.xticks(
    list(x),
    igg["condition"],
    rotation=45,
    ha="right"
)

plt.ylabel("Final IgG")
plt.title("Final IgG: Experimental Conditions vs Reference")
plt.legend()

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURES_DIR,
        "igg_reference_comparison.png"
    ),
    dpi=300
)

plt.close()


# ==========================================
# 4. LACTATE DEVIATION
# ==========================================

lactate = comparison.groupby(
    "condition"
)[
    "final_lactate_percent_change"
].mean().reset_index()

lactate = lactate.sort_values(
    "final_lactate_percent_change"
)

plt.figure(figsize=(10, 6))

plt.barh(
    lactate["condition"],
    lactate["final_lactate_percent_change"]
)

plt.axvline(
    0,
    linewidth=1
)

plt.xlabel("Mean Change from Reference (%)")
plt.ylabel("Process Condition")
plt.title("Final Lactate Deviation from Reference")

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURES_DIR,
        "lactate_deviation.png"
    ),
    dpi=300
)

plt.close()


# ==========================================
# 5. DEVIATION CLASSIFICATION
# ==========================================

deviation = pd.read_csv(
    os.path.join(
        RESULTS_DIR,
        "deviation_report.csv"
    )
)

classification = (
    deviation["classification"]
    .value_counts()
)

plt.figure(figsize=(8, 6))

plt.bar(
    classification.index,
    classification.values
)

plt.xlabel("Deviation Classification")
plt.ylabel("Number of Features")
plt.title("BioFlow Deviation Classification")

plt.tight_layout()

plt.savefig(
    os.path.join(
        FIGURES_DIR,
        "deviation_classification.png"
    ),
    dpi=300
)

plt.close()


print("\n========================================")
print("BIOFLOW VISUALIZATION COMPLETED")
print("========================================")

print(
    f"Figures saved to: {FIGURES_DIR}/"
)

for file in sorted(os.listdir(FIGURES_DIR)):
    if file.endswith(".png"):
        print(f"✓ {file}")
