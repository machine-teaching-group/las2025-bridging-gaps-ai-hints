import json

from utils.ai_utils import ask_chatgpt


hint_prompt = [
    {
        "role": "system",
        "content": "You are a helpful assistant.",
    },
    {
        "role": "user",
        "content": """
I'm working on a Python programming problem. The current program below is not working well. Can you help by giving a hint?

{problem_description}
{output}
{program_code}
{reference_program}

(1) Can you describe the bug(s) in this program and the required fixes?

(2) Can you provide a hint about one bug in this program? Do not give the answer or any code. If there's an obvious bug, direct me to the location of the bug. If there's a conceptual misunderstanding, offer me a conceptual refresher. Limit your response for the hint to a sentence or two at most. Be as socratic as possible, and be super friendly.

Provide your response in JSON format, using the field names "explanation" and "hint" for (1), and (2) respectively. Do not output anything other than the JSON.
        """.strip()
    }
]


def generate_hint(
        problem_description,
        program_code,
        buggy_output,
        expected_output,
        reference_program
):
    # Prepare a prompt for the AI
    prompt = hint_prompt.copy()

    problem_description_component = f"Problem description:\n{problem_description}\n\n"
    program_code_component = f"Buggy program:\n```\n{program_code}\n```\n\n"
    output_component = f"The buggy program's output:\n{buggy_output}\nThe expected output:\n{expected_output}\n\n"
    if reference_program:
        reference_program_component = f"The fixed program of the buggy program above:\n```\n{reference_program}\n```\n\n"
    else:
        reference_program_component = ""
    prompt[1]["content"] = prompt[1]["content"].format(
        problem_description=problem_description_component,
        program_code=program_code_component,
        output=output_component,
        reference_program=reference_program_component,
    )
    # print(f"Hint Prompt:")
    # print(f"System:\n{prompt[0]['content']}")
    # print(f"User:\n{prompt[1]['content']}")
    # print("---")

    # Query the AI for a hint
    response = ask_chatgpt(
        messages=prompt,
        model='gpt-4-turbo-2024-04-09',
        temperature=0,
        n=1,
        response_format="json_object",
    )
    # print(f"Hint response: {response}")

    if response.choices:
        response_content = response.choices[0].message.content
        response_json = json.loads(response_content)
        explanation, hint = response_json["explanation"], response_json["hint"]
        # print(f"Explanation: {explanation}")
        # print(f"Hint: {hint}")
        return hint
    
    return None


def assess_reflection_substantial(reflection_answer: str) -> bool:
    """
    Apply simple rules to estimate the usefulness of student's reflection for hint generation
    """
    if reflection_answer is None:
        return False

    if len(reflection_answer.strip().split()) < 3:  # fewer than 3 words
        return False

    return True