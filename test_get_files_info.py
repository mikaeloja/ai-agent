from functions.get_files_info import get_files_info

print("Result for current directory:")
result = get_files_info("calculator", ".")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for 'pkg' directory:")
result = get_files_info("calculator", "pkg")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for '/bin' directory:")
result = get_files_info("calculator", "/bin")
print("\n".join("  " + line for line in result.splitlines()))

print("Result for '../' directory:")
result = get_files_info("calculator", "../")
print("\n".join("  " + line for line in result.splitlines()))
