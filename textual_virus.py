#Feature 2

#Ask the user for the input of the mortality rate 
def read_mortality_rate():
    while True:
        mortality_rate = input("Enter the mortality rate of the virus (a number between 1 and 100):")
        try:
            float(mortality_rate)
            return float(mortality_rate)
        except ValueError:
                print("Invalid entry, please enter a new number")

print(read_mortality_rate())

#Ask the user for the input of the contamination rate 
def read_contamination_rate():
    while True:
        contamination_rate = input("Enter the contamination rate of the virus (a number between 1 and 100):")
        try:
            float(contamination_rate)
            return float(contamination_rate)
        except ValueError:
                print("Invalid entry, please enter a new number")
                

#Ask the user for the mortality time 
def read_mortality_time():
    while True:
        mortality_time = input("Enter the contamination rate of the virus (a number between 1 and 100):")
        if mortality_time.isdigit:
            return int(mortality_time)
        else: 
            print("Invalid entry, please enter a new number")