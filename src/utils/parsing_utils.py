import re
from typing import Optional


def strip_line(line: str) -> str:
    """Remove trailing spaces and tabs"""
    line = re.sub(r"[\t ]+$", "", line)
    return line


def strip_program(program: Optional[str]) -> Optional[str]:
    """Remove redundant spaces and empty-lines such as leading empty-lines and trailing spaces/empty-lines"""
    if program is None:
        return None

    # remove trailing empty line at the beginning of the program
    program = program.lstrip("\n")
    # remove trailing spaces at the end of the program
    program = re.sub(r"[\r\n\t ]+$", "", program)
    # remove trailing spaces at the end of each line
    lines = program.split("\n")
    lines = [strip_line(line) for line in lines]
    program = "\n".join(lines)
    # append an end-line at the end of the program
    program += "\n"

    return program


def extract_fixed_program(llm_answer: str):
    """
    Extract the fixed program from the answer of the LLM.
    The fixed program is assumed to be the longest piece of code (enclosed by two ```) in the answer.
    :param llm_answer:
    :return: str, the fixed program
    """
    boundary = "```"  # separate code and text
    bound_places = [m.start() for m in re.finditer(boundary, llm_answer)]

    longest_code = ""

    for i in range(0, len(bound_places), 2):
        code_start_pos = bound_places[i] + 3
        if i + 1 < len(bound_places):
            code_end_pos = bound_places[i + 1]
        else:  # if there is no ending boundary, we assume the code stretch until the end of the answer
            code_end_pos = len(llm_answer)

        code = llm_answer[code_start_pos:code_end_pos]
        if code.startswith("python\n"):
            code = code[7:]  # remove "python\n"

        if len(code) > len(longest_code):
            longest_code = code

    longest_code = strip_program(longest_code)

    return longest_code
