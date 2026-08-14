import os
import time
from dbos import DBOS, DBOSConfig


@DBOS.step()
def step_1():
    print("\n[STEP 1] Loading research data...")
    time.sleep(2)
    print("[STEP 1] Completed.")
    return "data_loaded"


@DBOS.step()
def step_2():
    print("\n[STEP 2] Extracting bioprocess features...")
    time.sleep(2)
    print("[STEP 2] Completed.")
    return "features_extracted"


@DBOS.step()
def step_3():

    print("\n[STEP 3] Running long analysis...")

    for i in range(20):

        print(f"[STEP 3] Progress: {i + 1}/20")

        if i == 4:
            print("\n*** RECOVERY TEST PAUSE ***")
            print("Press Control+C within 30 seconds")
            print("to simulate process interruption.\n")
            time.sleep(30)

        time.sleep(1)

    print("[STEP 3] Completed.")
    return "analysis_completed"


@DBOS.step()
def step_4():

    print("\n[STEP 4] Generating final report...")
    time.sleep(2)

    print("[STEP 4] Completed.")

    return "report_generated"


@DBOS.workflow()
def bioflow_recovery_workflow():

    result1 = step_1()
    result2 = step_2()
    result3 = step_3()
    result4 = step_4()

    print("\n========================================")
    print("BIOFLOW CRASH-RECOVERY SUCCESS")
    print("========================================")

    print(result1)
    print(result2)
    print(result3)
    print(result4)

    return "workflow_completed"


if __name__ == "__main__":

    config: DBOSConfig = {
        "name": "bioflow-final-demo",
        "application_version": "1.0.0",
        "system_database_url": os.environ.get(
            "DBOS_SYSTEM_DATABASE_URL"
        ),
    }

    DBOS(config=config)
    DBOS.launch()

    print("\nBioFlow final recovery demonstration")

    bioflow_recovery_workflow()
