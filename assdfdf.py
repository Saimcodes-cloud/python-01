inp = input("Enter me a number: ")
# GRace Ful error handling
try: 
    inp_int = int(inp)
    print(2/inp_int)
except ZeroDivisionError as e:
    print(f"An error occured: {e}")
except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unkown Error: {e}")
else:
    print("cod has run succesfully.")
finally:
    print("Opeartion completed..")