from pathlib import Path
import json


RESULTS_DIR = Path("results")


def calculate_metrics(total_mutants, detected_mutants,
                      successful_repairs,
                      repair_times=None,
                      validation_times=None):

    failed_repairs = total_mutants - successful_repairs

    detection_rate = (
        detected_mutants / total_mutants * 100
        if total_mutants > 0 else 0
    )

    repair_success_rate = (
        successful_repairs / total_mutants * 100
        if total_mutants > 0 else 0
    )

    # اگر زمان‌ها ارائه نشده باشند، لیست خالی در نظر گرفته می‌شود
    repair_times = repair_times or []
    validation_times = validation_times or []

    # محاسبه مجموع زمان‌ها
    total_repair_time = sum(repair_times)
    total_validation_time = sum(validation_times)

    # محاسبه میانگین زمان‌ها
    average_repair_time = (
        total_repair_time / len(repair_times)
        if repair_times else 0
    )

    average_validation_time = (
        total_validation_time / len(validation_times)
        if validation_times else 0
    )

    metrics = {
        "Total Mutants": total_mutants,
        "Detected Mutants": detected_mutants,
        "Successful Repairs": successful_repairs,
        "Failed Repairs": failed_repairs,
        "Detection Rate (%)": round(detection_rate, 2),
        "Repair Success Rate (%)": round(repair_success_rate, 2),

        "Total Repair Time (seconds)": round(total_repair_time, 6),
        "Average Repair Time (seconds)": round(average_repair_time, 6),

        "Total Validation Time (seconds)": round(total_validation_time, 6),
        "Average Validation Time (seconds)": round(average_validation_time, 6)
    }

    return metrics


def save_metrics(metrics):

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output_file = RESULTS_DIR / "evaluation_report.json"

    with output_file.open("w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4, ensure_ascii=False)

    print("\n========== EVALUATION RESULTS ==========")

    for name, value in metrics.items():
        print(f"{name}: {value}")

    print("========================================")

    print("Evaluation report saved:", output_file)

    return output_file

def save_experiment_history(metrics):

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    history_file = RESULTS_DIR / "experiment_history.json"

    # خواندن تاریخچه قبلی
    if history_file.exists():
        with history_file.open("r", encoding="utf-8") as file:
            history = json.load(file)
    else:
        history = []

    # ایجاد رکورد جدید
    from datetime import datetime

    experiment = {
        "Experiment Number": len(history) + 1,
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Metrics": metrics
    }

    history.append(experiment)

    # ذخیره تاریخچه جدید
    with history_file.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=4, ensure_ascii=False)

    print("\nExperiment history saved:", history_file)

    return history_file