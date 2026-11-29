from pathlib import Path
import json
import matplotlib.pyplot as plt


# مسیر فایل تاریخچه آزمایش‌ها
HISTORY_FILE = Path("results/experiment_history.json")

# مسیر ذخیره نمودارها
CHARTS_DIR = Path("results/charts")


def load_experiment_history():

    if not HISTORY_FILE.exists():
        print("Error: Experiment history file not found.")
        return []

    with HISTORY_FILE.open("r", encoding="utf-8") as file:
        history = json.load(file)

    if not history:
        print("Error: Experiment history is empty.")
        return []

    return history


def generate_charts():

    history = load_experiment_history()

    if not history:
        return

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # استخراج شماره آزمایش‌ها
    experiment_numbers = [
        item["Experiment Number"]
        for item in history
    ]

    # استخراج معیارهای ارزیابی
    repair_times = [
        item["Metrics"]["Average Repair Time (seconds)"]
        for item in history
    ]

    validation_times = [
        item["Metrics"]["Average Validation Time (seconds)"]
        for item in history
    ]

    detection_rates = [
        item["Metrics"]["Detection Rate (%)"]
        for item in history
    ]

    repair_success_rates = [
        item["Metrics"]["Repair Success Rate (%)"]
        for item in history
    ]

    # نمودار اول: میانگین زمان ترمیم
    plt.figure(figsize=(9, 5))

    plt.plot(
        experiment_numbers,
        repair_times,
        marker="o"
    )

    plt.title("Average Repair Time")
    plt.xlabel("Experiment Number")
    plt.ylabel("Time (seconds)")
    plt.xticks(experiment_numbers)
    plt.grid(True)

    plt.savefig(
        CHARTS_DIR / "average_repair_time.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # نمودار دوم: میانگین زمان اعتبارسنجی
    plt.figure(figsize=(9, 5))

    plt.plot(
        experiment_numbers,
        validation_times,
        marker="o"
    )

    plt.title("Average Validation Time")
    plt.xlabel("Experiment Number")
    plt.ylabel("Time (seconds)")
    plt.xticks(experiment_numbers)
    plt.grid(True)

    plt.savefig(
        CHARTS_DIR / "average_validation_time.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    # نمودار سوم: نرخ شناسایی و موفقیت ترمیم
    plt.figure(figsize=(9, 5))

    plt.plot(
        experiment_numbers,
        detection_rates,
        marker="o",
        label="Detection Rate"
    )

    plt.plot(
        experiment_numbers,
        repair_success_rates,
        marker="s",
        label="Repair Success Rate"
    )

    plt.title("Detection and Repair Success Rates")
    plt.xlabel("Experiment Number")
    plt.ylabel("Rate (%)")
    plt.xticks(experiment_numbers)
    plt.ylim(0, 105)
    plt.grid(True)
    plt.legend()

    plt.savefig(
        CHARTS_DIR / "success_rates.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

    print("\nAll charts generated successfully.")

    print("Charts saved in:", CHARTS_DIR)

    print("\nGenerated files:")

    print("1. average_repair_time.png")
    print("2. average_validation_time.png")
    print("3. success_rates.png")


if __name__ == "__main__":
    generate_charts()