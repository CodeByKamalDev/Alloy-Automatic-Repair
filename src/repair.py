
from pathlib import Path

MUTANT_DIR = Path("models/mutants")
REPAIRED_DIR = Path("repaired")

PATTERNS = [
    {
        "name": "REPAIR_01",
        "old": "lone s.groups",
        "new": "one s.groups"
    },
    {
        "name": "REPAIR_02",
        "old": "some s.groups",
        "new": "one s.groups"
    }
]


def repair_file(mutant_file):

    code = mutant_file.read_text(encoding="utf-8")

    for pattern in PATTERNS:

        if pattern["old"] in code:

            repaired_code = code.replace(
                pattern["old"],
                pattern["new"],
                1
            )

            REPAIRED_DIR.mkdir(
                parents=True,
                exist_ok=True
            )

            output = REPAIRED_DIR / (
                mutant_file.stem + "_repaired.als"
            )

            output.write_text(
                repaired_code,
                encoding="utf-8"
            )

            print("Applied:", pattern["name"])
            print("Saved:", output)

            return output

    print("No repair pattern matched:", mutant_file.name)
    return None


def repair_all():

    if not MUTANT_DIR.exists():
        print("No mutants directory found.")
        return []

    repaired = []

    for file in MUTANT_DIR.glob("*.als"):

        result = repair_file(file)

        if result is not None:
            repaired.append(result)

    return repaired


if __name__ == "__main__":
    repair_all()
