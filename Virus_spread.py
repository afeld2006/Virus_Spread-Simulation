#Feature 1
import random as rd

#Create a grid of 1500 person of healthy people
def create_grid():
    grid = []
    for i in range (0,50):
        row=[]
        for j in range (0,50):
            row.append('o')
        grid.append(row)
    return grid

#One person is randmoly contaminated in the string
def random_contamination(grid):
    x = rd.randint(0, len(grid)-1)
    y = rd.randint(0, len(grid[0])-1)
    grid[x][y] = 'x'
    return grid

#Create the initial grid
def init_grid():
    grid = random_contamination(create_grid())
    return grid 

#Grid to string
def grid_to_string(grid):
    grid_display = ''
    for row in grid:
        for element in row:
            tile = ' ' + element
            grid_display = grid_display + tile
        grid_display = grid_display +'\n'
    return grid_display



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

def find_coordinates_of_contaminated_people(grid):
    contaminated_people = []
    for row_nb in range(0,len(grid)):
        for column_number in range (0,len(grid[0])):
            if grid[row_nb][column_number] == 'x':
                coordinates_contaminated_person = row_nb, column_number
                contaminated_people.append(coordinates_contaminated_person)
    return contaminated_people
    
print(find_coordinates_of_contaminated_people(init_grid()))

