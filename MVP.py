#Feature 1
import random as rd
import time

#Create a grid of 1500 person of healthy people
def create_grid():
    grid = []
    for i in range (0,50):
        row=[]
        for j in range (0,50):
            row.append('o')
        grid.append(row)
            
    return grid
def create_empty_grid():
    grid = []
    for i in range (0,50):
        row=[]
        for j in range (0,50):
            row.append(' ')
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
            grid_display = grid_display + tile
        grid_display = grid_display +'\n'
    return grid_display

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


def multiple_contamination(contamination_rate):
    grid = init_grid()   
    for i in range (0, 2):
        grid = contaminate_people(grid, contamination_rate)
    return grid
#Feature 2

#Ask the user for the input of the mortality rate 
def read_mortality_rate():
    while True:
        mortality_rate = input("Enter the mortality rate of the virus (a percentage between 0 and 100):")
        try:
            float(mortality_rate)
            if not 0 <= float(mortality_rate) <= 100:
                print("Invalid entry, please enter a new number:")
            else: 
                return float(mortality_rate)
        except ValueError:
            print("Invalid entry, please enter a new number:")


#Ask the user for the input of the contamination rate 
def read_contamination_rate():
    while True:
        contamination_rate = input("Enter the contamination rate of the virus (a percentage between 0 and 100):")
        try:
            float(contamination_rate)
            if not 0 <= float(contamination_rate) <= 100:
                print("Invalid entry, please enter a new number:")
            else: 
                return float(contamination_rate)
        except ValueError:
            print("Invalid entry, please enter a new number:")
                

#Ask the user for the mortality time 
def read_mortality_time():
    while True:
        mortality_time = input("Enter how long (in days) it takes to die/heal from the virus (a positive integer):")
        try:
            int(mortality_time)
            if not 0 <= int(mortality_time):
                print("Invalid entry, please enter a new number:")
            else: 
                return int(mortality_time)
        except ValueError:
            print("Invalid entry, please enter a new number:")

#check alive function 
def check_there_is_one_sick(grid):
    count_sick = 0                  # initiate the number of sick people at 0 to recount every time we occur the function
    for row in grid:
        for element in row:     # go through every single element of the grid
            if element == 'x':      # 'x' symbolizes sick
                count_sick += 1
    if count_sick > 0:      
        return True     # there is at least one sick person
    else:
        return False

#check if the whole population is dead
def check_dead(grid):
    count_dead = 0              # initiate the number of dead people at 0 to recount every time we occur the function
    for row in grid:
        for element in row:     # go through every single element of the grid
            if element == ' ':      # ' ' symbolizes dead
                count_dead += 1
    if count_dead == len(grid)*len(grid[0]):        # number of people in total since the grid is a rectangle of width len(grid[0]) and of length len(grid)
        return True
    else:
        return False

#Once someone is sick, he dies or recovers, choose his destiny/future
def destiny(x, y, grid, mortality_rate):      
    if grid[x][y] == 'x':
        if rd.uniform(0,100) < mortality_rate:      # probability of dying
            return True         # he will die
        else:
            return False        # he will heal


def create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate):
    time_of_death = (time_period + mortality_time)
    time_of_heal = - (time_period + mortality_time)
    for row_nb in range (0,len(destiny_grid)):
        for column_nb in range (0,len(destiny_grid[0])):
            if grid[row_nb][column_nb] == 'x' and destiny_grid[row_nb][column_nb] == ' ': # only for those who juste became sick
                if destiny(row_nb, column_nb, grid, mortality_rate) == True:
                    destiny_grid[row_nb][column_nb] = time_of_death          # fix a time at which the infected will die ( in a certain time = mortality_time)
                elif destiny(row_nb, column_nb, grid, mortality_rate) == False:
                    destiny_grid[row_nb][column_nb] = time_of_heal       # instead of dying like above, the infected will be healed at the end of the mortality time (an approximation of when they should heal approximately)
                else:
                    destiny_grid[row_nb][column_nb] = ' '
    return destiny_grid
def final_stats(grid):
    nb_dead = sum(row.count(' ') for row in grid)
    nb_healed = sum(row.count('~') for row in grid)
    nb_never_sick = sum(row.count('o') for row in grid)
    nb_infected = nb_healed + nb_dead


    stats = ""
    if nb_infected != len(grid) * len(grid[0]):
        stats+=f"The total number of people who have been infected is: {nb_infected}.\n"
    else:
        stats+="Everyone was infected.\n"
    if nb_healed != 0:
        stats+=f"The total number of people who have been healed is: {nb_healed}.\n"
    else:
        stats+="No one was healed."
    if nb_dead == len(grid) * len(grid[0]):
        stats+="Everyone died."
    elif nb_dead != 0:
        stats += f"The total number of people who have died due to the disease is: {nb_dead}.\n"
    else:
        stats+="No one died.\n"
    if nb_never_sick != 0:
        stats+= f"{nb_never_sick} people have never been contaminated.\n"
    else:
        stats+= "Everyone has been contaminated.\n"
    return stats

# grid = init_grid()
# print(final_stats(grid))
def final_simulation():
    grid = init_grid() 
    destiny_grid = create_empty_grid()
    mortality_rate = read_mortality_rate()
    contamination_rate = read_contamination_rate()
    mortality_time = read_mortality_time()
    time_period = 0
    
    while check_there_is_one_sick(grid):       #until the maximum time is reached or no one is sick anymore
        grid = contaminate_people(grid,contamination_rate)
        print(grid_to_string(grid))
        destiny_grid = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate)
        time.sleep(0.1) # We allow time (1 second) for the audience to observe the progression of the pandemic's contamination.
        for row_nb in range (0,len(grid)):
            for column_nb in range (0,len(grid[0])):
                if destiny_grid[row_nb][column_nb] == time_period:
                    grid[row_nb][column_nb] = ' '       # ' ' =  dead
                if destiny_grid[row_nb][column_nb] == - time_period:
                    grid[row_nb][column_nb] = '~'       # '~' = healed (can't contaminate anymore)
        time_period += 1
        if time_period == 1:
            print("The pandemic started yesterday.")
        else:
            print("The pandemic started", time_period, "days ago.")
    print(grid_to_string(grid))
    if check_dead(grid):
        print("The virus killed everyone! RIP")
    if not check_there_is_one_sick(grid):
        print("No one is sick! The simulation is over!")
    print(final_stats(grid))
final_simulation()
