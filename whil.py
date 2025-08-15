# Print "Python is fun!" 5 times using a loop.
# x = 0
# lim = int(input("Limit: "))
# while x < lim:
#     x += 1
#     print(x)

# Print numbers from 1 to 10 using a while loop.


# Print even numbers from 2 to 20.

# #Check a password input: keep asking until it matches `"python@123"`.
# stored_pswd = "pyhon@123"
# tries = 1

# while tries <= 3:
#     pswd = input("Password: ")
#     if pswd == stored_pswd:
#         print("You in!")
#         break
#     else:
#         print("Invalid Password")
#     tries += 1


# Print table of 5 (in form of `5 x 1 = 5`).
# f-strings

n = int(input("Number: "))
idx = 1
lim = int(input("Range: "))

while idx<= lim:
    print(f"{n} x {idx} = {n*idx}")
    idx += 1

