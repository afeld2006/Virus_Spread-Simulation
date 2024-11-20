import random as rd
import tkinter as tk
import time

# Create a grid of 1500 healthy people
def create_grid():
    grid = []
    for i in range(50):
        row = []
        for j in range(50):
            row.append('o')
        grid.append(row)
    return grid


def create_empty_grid():
    grid = []
    for i in range(50):
        row = []
        for j in range(50):
            row.append(' ')
        grid.append(row)
    return grid

def grid_to_string(grid):
    grid_display = ''
    for row in grid:
        for element in row:
            tile = ' ' + str(element)
            grid_display = grid_display + tile
        grid_display = grid_display +'\n'
    return grid_display

# One person is randomly contaminated
def random_contamination(grid):
    x = rd.randint(0, len(grid) - 1)        # len(grid) - 1 is the biggest index possible
    y = rd.randint(0, len(grid[0]) - 1)     # len(grid)[0] - 1 is the biggest index possible
    grid[x][y] = 'x'
    return grid

# Create the initial grid
def init_grid():
    grid = random_contamination(create_grid())
    return grid

# Find the contaminated people
def find_contaminated_people(grid):
    contaminated_people = []
    for row in range(0, len(grid)):
        for element in range(0, len(grid[0])):
            if grid[row][element] == 'x':
                contaminated_people_coordinates = (row, element)
                contaminated_people.append(contaminated_people_coordinates)
    return contaminated_people

# Contaminate people
def contaminate_people(grid, contamination_rate):
    list_contaminated = find_contaminated_people(grid)  # Get the contaminated people once
    # above = grid[x-1][y]
    # left = grid[x][y-1]
    # right = grid[x][y+1]
    # under = grid[x+1][y]
    for x, y in list_contaminated:  # Loop through all contaminated people
        if x - 1 >= 0 and grid[x-1][y] != '~' and grid[x-1][y] != ' ':      # verify that the box above is in the grid and can be contaminated (not dead or healed)
            if rd.uniform(0, 100) <= contamination_rate:    #probability of being contaminated
                grid[x-1][y] = 'x'  # contaminate him
        if y - 1 >= 0 and grid[x][y-1] != '~' and grid[x][y-1] != ' ':  # verify that the box on the left is in the grid and can be contaminated (not dead or healed)
            if rd.uniform(0, 100) <= contamination_rate:    #probability of being contaminated
                grid[x][y-1] = 'x'  # contaminate him
        if x + 1 < len(grid) and grid[x+1][y] != '~' and grid[x+1][y] != ' ':   # verify that the box under is in the grid and can be contaminated (not dead or healed)
            if rd.uniform(0, 100) <= contamination_rate:    #probability of being contaminated
                grid[x+1][y] = 'x'  # contaminate him
        if y + 1 < len(grid[0]) and grid[x][y+1] != '~' and grid[x][y+1] != ' ':    # verify that the box on the right is in the grid and can be contaminated (not dead or healed)
            if rd.uniform(0, 100) <= contamination_rate:    #probability of being contaminated
                grid[x][y+1] = 'x'      # contaminate him
    return grid

# Check if there's at least one sick person
def check_there_is_one_sick(grid):
    count_sick = 0
    for row in grid:
        for element in row:  #go through every element in the grid 
            if element == 'x':
                count_sick += 1
    return count_sick > 0   # True or False 


# Check if the whole population is dead
def check_dead(grid):
    count_dead = 0
    for row in grid:
        for element in row:
            if element == ' ':
                count_dead += 1
    return count_dead == len(grid) * len(grid[0])

def read_mortality_rate():
    while True:
        mortality_rate = input("Enter the mortality rate of the virus (a number between 1 and 100): ")
        try:
            float(mortality_rate)
            return float(mortality_rate)
        except ValueError:
            print("Invalid entry, please enter a new number")


# Ask the user for the input of the contamination rate
def read_contamination_rate():
    while True:
        contamination_rate = input("Enter the contamination rate of the virus (a number between 1 and 100): ")
        try:
            float(contamination_rate)
            return float(contamination_rate)
        except ValueError:
            print("Invalid entry, please enter a new number")


# Ask the user for the mortality time
def read_mortality_time():
    while True:
        mortality_time = input("Enter the mortality time of the virus (a number between 1 and 100): ")
        if mortality_time.isdigit():
            return int(mortality_time)
        else:
            print("Invalid entry, please enter a new number")

# Decide whether a person dies or heals
def destiny(mortality_rate):
    return rd.uniform(0, 100) < mortality_rate  # True if they die, False if they heal


# Create a destiny grid
def create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate):
    time_of_death = time_period + mortality_time
    time_of_heal = -(time_period + mortality_time)      # we put in the negative value to dissociate the value of those who will die and those who will heal
    for row_nb in range(0,len(destiny_grid)):
        for column_nb in range(0,len(destiny_grid[0])):
            if grid[row_nb][column_nb] == 'x' and destiny_grid[row_nb][column_nb] == ' ':       # only those who have just been infected
                if destiny(mortality_rate):    #if they die
                    destiny_grid[row_nb][column_nb] = time_of_death
                else:       # if they heal
                    destiny_grid[row_nb][column_nb] = time_of_heal
    return destiny_grid


# Final statistics function
def final_stats(grid):
    nb_dead = 0
    nb_healed = 0
    nb_infected = 0
    nb_never_sick = 0
    for row_nb in range (0,len(grid)):
        for column_nb in range (0,len(grid[0])):
            element = grid[row_nb][column_nb]
            if element == 'o':
                nb_never_sick += 1
            elif element == ' ':
                nb_dead += 1
            elif element == '~':
                nb_healed += 1
    nb_infected = nb_healed + nb_dead
    if nb_infected != 2500:
        print("The total number of people who have been infected is:", nb_infected)
    else:
        print("Everyone was infected.")
    if nb_healed != 0:
        print("The total number of people who have been healed is:", nb_healed)
    else:
        print("No one was healed.")
    if nb_dead == 2500:
        print("Everyone died.")
    elif nb_dead != 0:
        print("The total number of people who have died due to the disease is:", nb_dead)
    else:
        print("No one died.")
    if nb_never_sick != 0:
        print(nb_never_sick, "people have never been contaminated.")
    else:
        print("Everyone has been contaminated.")

def end_message_all_death(grid,time_period):
    print("The virus killed everyone! RIP")
    final_stats(grid)
    print("The simulation has stopped after", time_period, "hours.")

def end_message(grid,time_period):
    print(grid_to_string(grid))
    final_stats(grid)
    print("The simulation has stopped after", time_period, "hours.")

def end_message_no_sick(grid,time_period):
    print(grid_to_string(grid))
    print("No one is sick! The simulation is over!")
    final_stats(grid)
    print("The simulation has stopped after", time_period, "hours.")
    

def final_simulation():
    # Define update delay (the time we will wait for the user to see the current state of the spread before updating it) and tracking variables
    update_delay = 100  # in milliseconds
    time_period = 0     # initiate the time at 0
   
    # create a tinker space with a title where we will display the simulation  
    window = tk.Tk()
    window.title("Pandemic Simulation")
    
    # Canvas dimensions
    grid = init_grid()  # initial grid
    cell_size = 15
    grid_width = len(grid[0])
    grid_height = len(grid)
    canvas_width = cell_size * grid_width
    canvas_height = cell_size * grid_height
    
    destiny_grid = create_empty_grid()     # originally the destiny grid is empty as no one is yet contaminated, thus no one has a destiny yet

    # Create a canvas in the upper left corner of specific dimensions
    canvas = tk.Canvas(window, width=canvas_width, height=canvas_height, bg="white")    # bg = background
    canvas.pack(side="top", anchor="nw")
    canvas.config(width=1000,height=1000)
    
    # Define the colors we will use to represent the different states of the people as a dictionary
    colors = {'o': "#c1f5a6", 'x': "#f5a6b5", '~': "#a6d9f5", ' ': "white"}
    
    # ask the user for the three inputs in order to simulate the disease of his choice
    mortality_rate = read_mortality_rate()
    contamination_rate = read_contamination_rate()
    mortality_time = read_mortality_time()
    
    time_period += 1
    # Final simulation function
    def update_grid():
        grid = contaminate_people(grid,contamination_rate)  # apply contamination
            
        destiny_grid = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate) # update destiny grid
        for row_nb in range (0,len(grid)):
            for column_nb in range (0,len(grid[0])):
                if destiny_grid[row_nb][column_nb] == time_period:
                    grid[row_nb][column_nb] = ' '       # ' ' =  dead
                if destiny_grid[row_nb][column_nb] == - time_period:
                    grid[row_nb][column_nb] = '~'       # '~' = healed (can't contaminate anymore)
        # Clear the canvas for the next display of the spread of the disease
        canvas.delete("all")

        # Draw the updated grid in colors
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                x1, y1 = j * cell_size, i * cell_size   #j*cell_size = where the pixel start =x1
                x2, y2 = x1 + cell_size, y1 + cell_size
                canvas.create_oval(x1, y1, x2, y2, fill=colors[cell])
            
        if check_there_is_one_sick(grid):
            window.after(100, update_grid)  # Continue updating the grid after 100 ms
        else:
            # Call the end message if the simulation is over
            if check_dead(grid):
                end_message_all_death(grid, time_period)
            elif not check_there_is_one_sick(grid):
                end_message_no_sick(grid, time_period)
            else:
                end_message(grid, time_period)
    
    window.after(100,update_grid)

# Run the simulation
final_simulation()