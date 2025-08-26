from pathlib import Path
from typing import Optional, Sequence

from run_program import run_program
from utils.edit_distance_utils import compute_edit_distance, program_to_essential_tokens


def select_best_repair_by_ed(
    buggy_program: str,
    repairs: Sequence[str],
    test_cases: str,
    execution_path: Path,
    timeout: int = 5,
) -> Optional[str]:
    """
    Input a list of repair programs.
    Select the best repair program: The correct program with the shortest edit distance to the buggy program.
    """
    if len(repairs) == 0:
        return None

    correct_repairs = [r for r in repairs if 
                       run_program(r, test_cases, execution_path, timeout)[0]]
    # print(f"There are {len(correct_repairs)} correct repairs.")

    # Select the program with the shortest edit distance
    buggy_tokens = program_to_essential_tokens(buggy_program)
    best_repair, minimum_ed = None, 1e9
    for repair in correct_repairs:
        ed = compute_edit_distance(
            buggy_tokens, program_to_essential_tokens(repair)
        )
        if ed < minimum_ed:
            minimum_ed = ed
            best_repair = repair
            # print(f"Updated new best repair with edit distance {minimum_ed}")

    return best_repair
