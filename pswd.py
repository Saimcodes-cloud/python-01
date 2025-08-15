log_in_mail = input("Your Email: ")
stored_mail = "email@gmail.com"

log_in_pswd = input("Password: ")
stored_pswd = "pswd@786"

if log_in_mail == stored_mail or log_in_pswd == stored_pswd:
    print("You successfully logged in!")
else:
    print("Incorrect Credentials!")