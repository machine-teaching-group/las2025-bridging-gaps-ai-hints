import sys
# You can add more test cases as desired.
# Below is some example test cases.

student_result = logs()

if not isinstance(student_result, list):
    print(f"The buggy program returned a {type(student_result)}, but it should return a list", file=sys.stderr)
    exit(1)

if len(student_result) != 979:
    print(f"The buggy program returned a list of length {len(student_result)}", file=sys.stderr)
    exit(1)

# ... Add more test cases here

print("Program passed all test cases.")
