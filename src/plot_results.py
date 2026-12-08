"""Charts comparing the proposed method with baseline/ablations."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CHARTS_DIR = Path("results/charts")
ORDER = ["MUT_ONLY", "NO_LOC", "NO_TPL", "PROPOSED", "AREPAIR", "BEAFIX"]


def _bars(ax, labels, vals, title, ylabel):
    bars = ax.bar(labels, vals)
    ax.bar_label(bars, fmt="%.1f", padding=2)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=.3)


def generate_charts(rep):
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    ov = {m: rep["overall"][m] for m in ORDER if m in rep["overall"]}
    labels = list(ov)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    x = range(len(labels))

    ax.bar(
        [i - .2 for i in x],
        [ov[m]["plausible_rate_%"] for m in labels],
        .4, label="Plausible"
    )
    ax.bar(
        [i + .2 for i in x],
        [ov[m]["correct_rate_%"] for m in labels],
        .4, label="Correct"
    )

    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("% of faults")
    ax.set_ylim(0, 105)
    ax.set_title("Repair rate: plausible vs correct")
    ax.legend()
    ax.grid(axis="y", alpha=.3)

    fig.savefig(CHARTS_DIR / "repair_rates.png", dpi=200, bbox_inches="tight")
    plt.close(fig)

    metrics = [
        ("overfitting_rate_%", "Overfitting rate", "%", "overfitting_rate.png"),
        ("avg_candidates", "Average candidates tried", "Candidates", "avg_candidates.png"),
        ("avg_seconds", "Average search time", "Seconds", "avg_time.png")
    ]

    for key, title, ylabel, filename in metrics:
        fig, ax = plt.subplots(figsize=(7, 4.2))

        if key in ("avg_candidates", "avg_seconds"):
            vals = [ov[m][key]["mean"] for m in labels]
            errors = [ov[m][key]["std"] for m in labels]
            bars = ax.bar(labels, vals, yerr=errors, capsize=4)
            ax.bar_label(bars, fmt="%.1f", padding=3)
        else:
            _bars(ax, labels, [ov[m][key] for m in labels], title, ylabel)

        ax.set_title(title)
        ax.set_ylabel(ylabel)
        ax.grid(axis="y", alpha=.3)

        fig.savefig(CHARTS_DIR / filename, dpi=200, bbox_inches="tight")
        plt.close(fig)

    print("charts saved in", CHARTS_DIR)