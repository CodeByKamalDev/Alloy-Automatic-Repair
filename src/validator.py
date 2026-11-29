#اجرای alloy و دریافت خروجی

import subprocess
from pathlib import Path

ALLOY_JAR = Path(r"C:\Program Files\WindowsApps\Alloy_6.2.0.0_x64__hsrhnfyp370ry\app\org.alloytools.alloy.dist.jar")


def validate_model(model_file):

    model_file = Path(model_file)

    if not ALLOY_JAR.exists():
        raise FileNotFoundError(
            f"Alloy JAR not found: {ALLOY_JAR}"
        )

    command = [
        "java",
        "-Djava.awt.headless=true",
        "-jar",
        str(ALLOY_JAR),
        "exec",
        "-q",
        "-o",
        "-",
        "-f",
        str(model_file.resolve())
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            #timeout=120
        )
        stdout = result.stdout or ""
        stderr = result.stderr or ""

        output = stdout + "\n" + stderr

        status = analyze_check_result(output, result.returncode)

        output += "\n\n========== ANALYSIS RESULT ==========\n"
        output += f"Validation Status: {status}\n"

        #print("\n========== ALLOY OUTPUT ==========")
        #print(output)
        #print("========== END ALLOY OUTPUT ======\n")
        

        Path("results").mkdir(exist_ok=True)

        report = Path("results") / (
            model_file.stem + "_validation.txt"
        )

        report.write_text(
            output,
            encoding="utf-8"
        )

        print("Model:", model_file)
        print("Return code:", result.returncode)
        print("Validation Status:", status)
        print("Report:", report)

        if result.returncode != 0:
            print("Analysis execution failed.")
            return "ERROR"

        return status

    except subprocess.TimeoutExpired:
        print("Analysis timeout.")
        return "TIMEOUT"

    except Exception as error:
        print("Validation error:", error)
        return "ERROR"


def analyze_check_result(output, return_code):
    """
    Analyze the output of an Alloy check command.
    """

    if return_code != 0:
        return "ERROR"

    if output is None:
        return "UNKNOWN"

    normalized = output.lower()

    # A solution found by CHECK is a counterexample.
    if "solution index" in normalized:
        return "COUNTEREXAMPLE"

    if "no counterexample found" in normalized:
        return "VALID"

    # Ignore known Java native-access warnings.
    warning_lines = [
        "warning:",
        "java.lang.system::load",
        "use --enable-native-access",
        "restricted methods will be blocked"
    ]

    meaningful_lines = [
        line.strip()
        for line in normalized.splitlines()
        if line.strip()
        and not any(warning in line for warning in warning_lines)
    ]

    # For this project, each model is expected to execute
    # the check command. No solution output means no
    # counterexample was found within the selected scope.
    if not meaningful_lines:
        return "VALID"

    return "UNKNOWN"