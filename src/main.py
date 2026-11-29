# مدیریت اجرای کل پروژه

from pathlib import Path

from src.mutation import generate_mutants
from src.repair import repair_file
from src.validator import validate_model
from src.evaluation import (
    calculate_metrics,
    save_metrics,
    save_experiment_history
)
from src.plot_results import generate_charts
import time


def main():

    print("=" * 45)
    print("ALLOY AUTOMATIC REPAIR SYSTEM")
    print("=" * 45)

    # متغیرهای ارزیابی
    total_mutants = 0
    detected_mutants = 0
    successful_repairs = 0

    # زمان‌های تمام جهش‌ها در این لیست‌ها ذخیره می‌شوند
    repair_times = []
    validation_times = []


    original = Path("models/original.als")

    print("\n[1] Validating original model")

    original_result = validate_model(original)

    print("Original Status:", original_result)

    print("\n[2] Generating mutants")

    mutants = generate_mutants()

    # تعداد کل جهش‌های تولیدشده
    total_mutants = len(mutants)

    print("\n[3] Validating mutants")

    for mutant in mutants:

        print("\nMutant:", mutant.name)

        result = validate_model(mutant)

        print("Mutant Status:", result)

        if result in ("ERROR", "TIMEOUT"):
            print("Could not analyze mutant.")
            continue

        # بررسی شناسایی جهش
        if result != "COUNTEREXAMPLE":
            print("Mutant violation was not detected.")
            continue

        detected_mutants += 1

        print("\n[4] Applying repair pattern")

        # شروع اندازه‌گیری زمان ترمیم
        repair_start = time.perf_counter()

        repaired = repair_file(mutant)

        # پایان اندازه‌گیری زمان ترمیم
        repair_end = time.perf_counter()

        repair_duration = repair_end - repair_start
        repair_times.append(repair_duration)

        print(f"Repair Time: {repair_duration:.6f} seconds")

        if repaired is None:
            print("Repair pattern not found.")
            continue

        print("\n[5] Validating repaired model")

        # شروع اندازه‌گیری زمان اعتبارسنجی
        validation_start = time.perf_counter()

        repaired_result = validate_model(repaired)

        # پایان اندازه‌گیری زمان اعتبارسنجی
        validation_end = time.perf_counter()

        validation_duration = validation_end - validation_start
        validation_times.append(validation_duration)

        print(f"Validation Time: {validation_duration:.6f} seconds")
        print("Repaired Status:", repaired_result)

        if repaired_result == "VALID":

            successful_repairs += 1
            print("Repair successful!")

        elif repaired_result in ("ERROR", "TIMEOUT"):

            print("Repaired model validation failed.")

        else:

            print("Repair was not successful.")

    # محاسبه معیارهای ارزیابی
    print("\n[6] Evaluating system performance")

    metrics = calculate_metrics(
        total_mutants,
        detected_mutants,
        successful_repairs,
        repair_times,
        validation_times
    )   

    # ذخیره گزارش
    save_metrics(metrics)
    save_experiment_history(metrics)
    #ایجاد نمودار
    generate_charts()

    print("\nPROJECT EXECUTION FINISHED")


if __name__ == "__main__":
    main()