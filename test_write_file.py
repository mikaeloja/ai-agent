from functions.write_file import write_file

print("Result for 'lorem.txt', 'wait, this isn\'t lorem ipsum':")
result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print("  " + result)

print("Result for 'pkg/morelorem.txt', 'lorem ipsum dolor sit amet':")
result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print("  " + result)

print("Result for '/tmp/temp.txt', 'this should not be allowed':")
result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print("  " + result)
