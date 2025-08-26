import argparse
from generate_hint import generate_hint
from generate_repair_program import generate_repair_program
from run_program import run_program


def main(args):
    # Read input files
    with open(args.problem_description, "r") as f:
        problem_description = f.read()

    with open(args.program, "r") as f:
        program_code = f.read()

    with open(args.test_cases, "r") as f:
        test_cases = f.read()

    with open(args.expected_output, "r") as f:
        expected_output = f.read()

    # Run student's program to obtain output
    correctness, buggy_output, _ = run_program(program_code, test_cases)

    if correctness:
        print("The program seems already correct.")
        return

    # Generate a repair program
    repair_program = generate_repair_program(
        problem_description,
        program_code,
        test_cases,
    )
    # print(f"Generated repair Program: {repair_program}")

    hint = generate_hint(
        problem_description,
        program_code,
        buggy_output,
        expected_output,
        repair_program,
    )
    print(f"Generated Hint: {hint}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate AIMS hints")
    parser.add_argument("--problem_description", type=str, required=True, help="Path to the problem description file")
    parser.add_argument("--program", type=str, required=True, help="Path to the program file")
    parser.add_argument("--test_cases", type=str, required=True, help="Path to the test cases file")
    parser.add_argument("--expected_output", type=str, required=True, help="Path to the expected output file")

    args = parser.parse_args()

    main(args)
