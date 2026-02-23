from functions.run_python_file import run_python_file

print("Result for 'main.py':")
result = run_python_file("calculator", "main.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'main.py' with args '['3 + 5']:")
result = run_python_file("calculator", "main.py", ["3 + 5"])
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'tests.py':")
result = run_python_file("calculator", "tests.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for '../main.py':")
result = run_python_file("calculator", "../main.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'nonexistent.py':")
result = run_python_file("calculator", "nonexistent.py")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'lorem.txt':")
result = run_python_file("calculator", "lorem.txt")
print("\n".join("  " + line for line in result.splitlines()))
