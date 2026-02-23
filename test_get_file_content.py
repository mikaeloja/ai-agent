from config import MAX_CHARS
from functions.get_file_content import get_file_content

print("Result for 'lorem.txt':")
result = get_file_content("calculator", "lorem.txt")
result_length = len(result)
result_truncated = result.endswith(f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]')
print("  " + f"Length: {result_length}" + "\n" + "  " + f"Contains truncation message: {result_truncated}")

print("Result for 'main.py':")
result = get_file_content("calculator", "main.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'pkg/calculator.py'")
result = get_file_content("calculator", "pkg/calculator.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for '/bin/cat'")
result = get_file_content("calculator", "/bin/cat")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'pkg/does_not_exist.py'")
result = get_file_content("calculator", "pkg/does_not_exist.py")
print("\n".join("  " + line for line in result.splitlines()))
