user_input = input("Give me a num: ") # Asked user for number
int_conv = float(user_input) # Converted given numerc-string to int
result = int_conv%2 == 0 # Checks wether on dividing by 2, remainder is zero or not.
print("Given num '" + user_input + "' is Even?: " + str(result)) # Prints the result.


a = 1
b = 2

result = (not(a>b) and not(b<a)) or a == b # olve