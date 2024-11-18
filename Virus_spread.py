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

#Find the contaminated people
def find_contaminated_people(grid):
    contaminated_people = []
    for row in range (0, len(grid)):
        for element in range (0, len(grid[0])):
            if grid[row][element] == 'x':
                contaminated_people_coordinates = row, element
                contaminated_people.append(contaminated_people_coordinates)
    return contaminated_people

# Contaminate people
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
    for i in range (0, 5):
        grid = contaminate_people(grid, contamination_rate)
    return grid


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


#check alive function 
def run_simulation(grid):
    count_alive = 0
    for row in grid:
        for element in row:
            if element == 'x' or element == 'o':
                count_alive += 1
    return count_alive


#check dead
def check_dead(grid):
    count_dead = 0
    for row in grid:
        for element in row:
            if element == 'd':
                count_dead += 1
    if count_dead == 2500:
        return True
    else:
        return False

#Once someone is sick, he dies or recovers
import random 

mortality_rate = read_mortality_rate
def destiny(grid, mortality_rate):
    for row in grid:
        for element in row:
            if element == 'x':
                if random.random() < mortality_rate/100:
                    element = ' '
                else:
                    element = '~'
    return grid


import tkinter as tk

# Represent the people by colored circles
def display_grid_with_circles(grid, contamination_rate, mortality_rate, update_delay=500):
    # Create the Tkinter window
    root = tk.Tk()
    root.title("Virus Spread Simulation")

    canvas_width = 750
    cell_size = canvas_width // len(grid) 
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_width, bg="white")
    canvas.pack()

    def update_grid():
        # Apply contamination and mortality progression
        contaminate_people(grid, contamination_rate)
        destiny(grid, mortality_rate)
        
        # Draw the updated grid
        canvas.delete("all")  # Clear the canvas
        for i, row in enumerate(grid):
            for j, element in enumerate(row):
                x1, y1 = j * cell_size, i * cell_size
                x2, y2 = x1 + cell_size, y1 + cell_size
                color = {"o": "#5ded58", "x": "#eb3838", "~": "#3734e3", " ": "white"}.get(element, "gray")
                canvas.create_oval(x1, y1, x2, y2, fill=color)

        # Continue updating the grid
        root.after(update_delay, update_grid)

    update_grid()  # Start the update loop
    root.mainloop()

# Get user inputs
contamination_rate = read_contamination_rate()
mortality_rate = read_mortality_rate()

# Display the initial grid and start dynamic updates
initial_grid = init_grid()
display_grid_with_circles(initial_grid, contamination_rate, mortality_rate)