
from pathlib import Path

MODEL_FILE = Path("models/original.als")
MUTANT_DIR = Path("models/mutants")

MUTATIONS = [
    {
        "name": "MUTANT_01",
        "old": "one s.groups",
        "new": "lone s.groups"
    },
    {
        "name": "MUTANT_02",
        "old": "one s.groups",
        "new": "some s.groups"
    }
]


def generate_mutants():
    if not MODEL_FILE.exists():
        print("Error: Original Alloy model not found:", MODEL_FILE)
        return []

    source = MODEL_FILE.read_text(encoding="utf-8")
    MUTANT_DIR.mkdir(parents=True, exist_ok=True)

    generated = []

    for mutation in MUTATIONS:
        if mutation["old"] not in source:
            print("Mutation skipped:", mutation["name"])
            continue

        mutant_code = source.replace(
            mutation["old"],
            mutation["new"],
            1
        )

        output = MUTANT_DIR / (mutation["name"] + ".als")
        output.write_text(mutant_code, encoding="utf-8")

        generated.append(output)
        print("Generated:", output)

    return generated


if __name__ == "__main__":
    generate_mutants()
