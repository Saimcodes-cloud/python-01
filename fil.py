# File I/O
# Input output.
# builtin funcition, user-defined function
# PEMDAS 23- 123+ (213**3 -23)
# P - Paratnhesis
# E - Exponent
# M - Multiply 
# D - Diviison
# A - Addition
# S - Subtract

# file = open("file.txt", "")
# content = file.read()
# print(content)

# Context Manager
def io_file(path, mode, cont=''):
    with open(path, mode) as file:
        if file.readable():
            return file.read()
        elif file.writable():
            return file.write(cont)
        else:
            return "I don't know what to do."

content = io_file("file2.txt", mode='x', cont='my')
print(content)
