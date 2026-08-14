import os
import pandas as pd
from dbos import DBOS, DBOSConfig


INPUT_FILE = "results/deviation_report.csv"
OUTPUT_FILE = "results/bioflow_final_report.csv"


# Biological interpretation rules used by this prototype.
# These are analytical rules, not GMP or clinical limits.

INTERPRETATION = {
    "Final VCC": {
        "increase": "POTENTIALLY_BENEFICIAL",
        "decrease": "POTENTIALLY_UNFAVORABLE"
    },

    "Final Viability": {
        "increase": "POTENTIALLY_BENEFICIAL",
        "decrease": "POTENTIALLY_UNFAVORABLE"
    },

    "Final IgG": {
        "increase": "POTENTIALLY_BENEFICIAL",
        "decrease": "POTENTIALLY_UNFAVORABLE"
    },

    "Final Lactate": {
        "increase": "POTENTIALLY_UNFAVORABLE",
        "decrease": "POTENTIALLY_BENEFICIAL"
    },

    "Final Glucose": {
        "increase": "CONTEXT_DEPENDENT",
        "decrease": "CONTEXT_DEPENDENT"
    },

    "Final Glutamine": {
        "increase": "CONTEXT_DEPENDENT",
        "decrease": "CONTEXT_DEPENDENT"
    },

    "Final Glutamate": {
        "increase": "CONTEXT_DEPENDENT",
        "decrease": "CONTEXT_DEPENDENT"
    }
}


@DBOS.step()
def generate_biological_report():

    print("\n========================================")
    print("PHASE 7: BIOLOGICAL INTERPRETATION")
    print("========================================")

    df = pd.read_csv(INPUT_FILE)

    print(
        f"Deviation records loaded: {len(df)}"
    )

    report_rows = []

    for _, row in df.iterrows():

        feature = row["feature"]
        direction = row["direction"]
        classification = row["classification"]

        # Handle low-baseline cases separately.
        if classification == "LOW-BASELINE":

            interpretation = "LOW_BASELINE_WARNING"

        elif classification == "NO DATA":

            interpretation = "NO_DATA"

        elif direction in ["UNKNOWN", "NO CHANGE"]:

            interpretation = "NO_CLEAR_EFFECT"

        elif classification == "NORMAL":

            interpretation = "NO_MAJOR_DEVIATION"

        elif feature in INTERPRETATION:

            interpretation = INTERPRETATION[
                feature
            ].get(
                direction.lower(),
                "CONTEXT_DEPENDENT"
            )

        else:

            interpretation = "CONTEXT_DEPENDENT"

        report_rows.append({
            "condition": row["condition"],
            "replicate": row["replicate"],
            "feature": feature,
            "reference_value": row[
                "reference_value"
            ],
            "experiment_value": row[
                "experiment_value"
            ],
            "percent_change": row[
                "percent_change"
            ],
            "direction": direction,
            "deviation_class": classification,
            "biological_interpretation": interpretation
        })

    report_df = pd.DataFrame(report_rows)

    os.makedirs(
        "results",
        exist_ok=True
    )

    report_df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print("\n========================================")
    print("BIOLOGICAL INTERPRETATION SUMMARY")
    print("========================================")

    print(
        report_df[
            "biological_interpretation"
        ].value_counts()
    )

    print(
        f"\nOutput: {OUTPUT_FILE}"
    )

    return report_df.to_dict(
        orient="records"
    )


@DBOS.step()
def generate_condition_summary(
    report_records
):

    df = pd.DataFrame(
        report_records
    )

    summary_rows = []

    for condition, group in df.groupby(
        "condition"
    ):

        beneficial = int(
            (
                group[
                    "biological_interpretation"
                ]
                == "POTENTIALLY_BENEFICIAL"
            ).sum()
        )

        unfavorable = int(
            (
                group[
                    "biological_interpretation"
                ]
                == "POTENTIALLY_UNFAVORABLE"
            ).sum()
        )

        context = int(
            (
                group[
                    "biological_interpretation"
                ]
                == "CONTEXT_DEPENDENT"
            ).sum()
        )

        warnings = int(
            (
                group[
                    "biological_interpretation"
                ]
                == "LOW_BASELINE_WARNING"
            ).sum()
        )

        high = int(
            (
                group[
                    "deviation_class"
                ]
                == "HIGH"
            ).sum()
        )

        moderate = int(
            (
                group[
                    "deviation_class"
                ]
                == "MODERATE"
            ).sum()
        )

        summary_rows.append({
            "condition": condition,
            "beneficial_features": beneficial,
            "unfavorable_features": unfavorable,
            "context_dependent_features": context,
            "low_baseline_warnings": warnings,
            "high_deviations": high,
            "moderate_deviations": moderate
        })

    summary_df = pd.DataFrame(
        summary_rows
    )

    summary_file = (
        "results/"
        "bioflow_condition_summary.csv"
    )

    summary_df.to_csv(
        summary_file,
        index=False
    )

    print("\n========================================")
    print("CONDITION-LEVEL SUMMARY")
    print("========================================")

    print(
        summary_df.to_string(
            index=False
        )
    )

    print(
        f"\nOutput: {summary_file}"
    )

    return summary_file


@DBOS.workflow()
def bioflow_report_workflow():

    report_records = (
        generate_biological_report()
    )

    summary_file = (
        generate_condition_summary(
            report_records
        )
    )

    print(
        "\nBioFlow biological reporting "
        "completed successfully."
    )

    return summary_file


if __name__ == "__main__":

    config: DBOSConfig = {
        "name": "bioflow",
        "application_version": "0.8.0",
        "system_database_url": os.environ.get(
            "DBOS_SYSTEM_DATABASE_URL"
        ),
    }

    DBOS(config=config)
    DBOS.launch()

    bioflow_report_workflow()
