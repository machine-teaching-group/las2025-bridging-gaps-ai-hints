from pathlib import Path
import resource
import subprocess


def run_program(
        program: str,
        test_cases: str,
        execution_path: Path = Path("src/utils/execution"),
        timeout: int = 5):
    """
    Run the student's program with the provided test cases.
    """
    # Write the testing program + test cases into a temporary file
    test_content = program + "\n" + test_cases
    test_program_path = execution_path / "test.py"
    with open(test_program_path, "w") as f:
        f.write(test_content)

    # Run the test file, capturing the output
    #   Ideally, the test should be run in a sandbox to prevent harmful behaviors
    #   Here, we just run it in a subprocess for simplicity
    usage_before = resource.getrusage(resource.RUSAGE_CHILDREN)
    try:
        test = subprocess.run(
            ["python", "test.py"],
            cwd=execution_path,
            capture_output=True,
            timeout=timeout,
        )
        test_stderr = test.stderr.decode().strip()
        if test_stderr:
            correctness = False
            buggy_output = test_stderr.split("\n")[-1]
        else:
            correctness = True
            buggy_output = ""
    except (TimeoutError, subprocess.TimeoutExpired):
        correctness = False
        buggy_output = "Time limit exceeded"
    usage_after = resource.getrusage(resource.RUSAGE_CHILDREN)
    elapsed_time = (usage_after.ru_utime - usage_before.ru_utime) + (usage_after.ru_stime - usage_before.ru_stime)

    # Remove the temporary test file
    test_program_path.unlink()

    # Return
    return correctness, buggy_output, elapsed_time
