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
    y = rd.randint(0, len(grid)-1)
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
            tile = ' ' + str(element)
            tile = ' ' + str(element)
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
            
#Feature 3
            
#Find the contaminated people
def find_contaminated_people(grid):
    contaminated_people = []
    for row in range (0, len(grid)):
        for element in range (0, len(grid[0])):
            if grid[row][element] == 'x':
                contaminated_people_coordinates = row, element
                contaminated_people.append(contaminated_people_coordinates)
    return contaminated_people

# #Contaminate people
def contaminate_people(grid, contamination_rate):
    list_contaminated = find_contaminated_people(grid)  # Get the contaminated people once
    for x, y in list_contaminated:  # Loop through all contaminated people
        if x - 1 >= 0 and grid[x-1][y] != '~' and grid[x-1][y] != ' ':  # Check the cell above
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x-1][y] = 'x'
        if y - 1 >= 0 and grid[x][y-1] != '~' and grid[x][y-1] != ' ':  # Check the cell to the left
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x][y-1] = 'x'
        if x + 1 < len(grid) and grid[x+1][y] != '~' and grid[x+1][y] != ' ':  # Check the cell below
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x+1][y] = 'x'
        if y + 1 < len(grid[0]) and grid[x][y+1] != '~' and grid[x][y+1] != ' ':  # Check the cell to the right
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x][y+1] = 'x'
    return grid


#Create a destiny grid to know if people will die or heal if they get infected
# def destiny(mortality_rate):
#     destiny_grid = init_grid()
#     for i in range (0, len(destiny_grid)):
#         for j in range(0, len(destiny_grid[0])):
#             if rd.uniform(0, 100) <= mortality_rate:
#                 destiny_grid[i][j] = 'D'
#             else:
#                 destiny_grid[i][j] = 'A'
#     return destiny_grid

def create_destiny_grid(mortality_rate):
    return [['D' if rd.uniform(0, 100) <= mortality_rate else 'A' for _ in range(50)] for _ in range(50)]
    
#Time passes
def time_passing(grid):
    time_grid = [[0 for i in range(50)] for i in range(50)]
    for i in range(0, len(time_grid)):
        for j in range(0, len(time_grid[0])): 
            if grid[i][j] == 'x':
                time_grid[i][j] += 1
    return time_grid
 
#The function indicates the final state of the person
def final_state(grid, mortality_rate, mortality_time):
    original_grid = grid
    for i in range(0, len(time_passing(original_grid))):
        for j in range(0, len(time_passing(original_grid)[0])):
            if time_passing(original_grid)[i][j] == mortality_time:
                if create_destiny_grid(mortality_rate)[i][j] == 'A':
                    grid[i][j]='~'
                else:
                    grid[i][j]=' '
    return grid 
       
#Whole function that takes everything:
def final_grid(mortality_rate, mortality_time, contamination_rate):
    # time_grid = [[0 for i in range(50)] for i in range(50)]
    destiny_grid = create_destiny_grid(mortality_rate)
    grid = init_grid()
    for i in range (0, 5):
        contaminate_people(grid, contamination_rate)
        time_passing(time_grid)
        final_state(grid, mortality_rate, mortality_time)
        print(grid_to_string(grid))
    return grid

# contaminate_people(grid, contamination_rate)
#         time_passing(grid, time_grid)
#         final_state(grid, time_grid, destiny_grid, mortality_time)
#         print(grid_to_string(grid))
#         print("\n" + "="*50 + "\n")


#Feature 4

#Check if everyone is dead 
def check_dead(grid):
    count_dead = 0
    for row in grid:
        for element in row:
            if element == ' ':
                count_dead += 1
    if count_dead == 2500:
        return True
    else:
        return False

