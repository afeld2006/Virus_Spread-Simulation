#Feature 2

#Ask the user for the input of the mortality rate 
def read_mortality_rate():
    while True:
        n = input("Enter the mortality rate of the virus (a number between 1 and 100):")
        try:
            float(n)
            return float(n)
        except ValueError:
                print("Invalid entry, please enter a new number")

print(read_mortality_rate())


# try:
#         float(value)
#         return float(n)
#     except ValueError:
#         return False