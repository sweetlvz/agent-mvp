import subprocess
import tempfile
import os

def clean_code(code: str):
    if "```" in code:
        code = code.split("```")[1]
        code = code.replace("python", "")
    return code.strip()

def run_tests(code, tests):
    code = clean_code(code)
    tests = clean_code(tests)

    with tempfile.TemporaryDirectory() as tmp:
        app_path = os.path.join(tmp, "app.py")
        test_path = os.path.join(tmp, "test_app.py")

        with open(app_path, "w") as f:
            f.write(code)

        with open(test_path, "w") as f:
            f.write(tests)

        result = subprocess.run(
            ["pytest", "-q"],
            cwd=tmp,
            capture_output=True,
            text=True,
            timeout=15
        )
        return result.stdout, result.stderr
