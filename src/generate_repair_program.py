import json
from pathlib import Path

from select_best_repair import select_best_repair_by_ed
from utils.ai_utils import ask_chatgpt
from utils.parsing_utils import extract_fixed_program


repair_prompt = [
    {
        "role": "system", 
        "content": "You are a helpful assistant.",
    },
    {
        "role": "user", 
        "content": """
I'm working on a Python programming problem. The current program below is not working well. Can you help in fixing this program with as few changes as possible? Below I first provide the problem description and then the current buggy program.

{problem_description}

{buggy_program}

Can you fix the above buggy program? Make sure that you make minimal possible changes needed to fix the program.
        """.strip()}
]


def generate_repair_program(
        problem_description,
        program_code,
        test_cases,
        execution_path: Path = Path("src/utils/execution"),
    ):
    # Prepare a prompt
    prompt = repair_prompt.copy()
    problem_description_component = f"Problem description:\n{problem_description}"
    buggy_program_component = f"Buggy program:\n```\n{program_code}\n```"
    prompt[1]["content"] = prompt[1]["content"].format(
        problem_description=problem_description_component,
        buggy_program=buggy_program_component,
    )
    # print(f"Prompt for program repair:")
    # print(f"System: {prompt[0]['content']}")
    # print(f"User: {prompt[1]['content']}")
    # print("---")

    # Query AI for repairs
    repairs = []
    request_output = ask_chatgpt(
        messages=prompt,
        model='gpt-4-turbo-2024-04-09',
        temperature=0.5,
        n=10,
        response_format="text",
    )

    for choice in request_output.choices:
        if choice.message and choice.message.content:
            llm_answer = choice.message.content
            llm_fix = extract_fixed_program(llm_answer)
            repairs.append(llm_fix)
        else:
            repairs.append("")

    # Select the best repair
    best_repair = select_best_repair_by_ed(program_code, repairs, test_cases, execution_path)

    return best_repair
