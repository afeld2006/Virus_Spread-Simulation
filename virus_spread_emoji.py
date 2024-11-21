import random as rd
import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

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
    stats_message = ""
    if nb_infected != 2500:
        stats_message += "The total number of people who have been infected is: " + str(nb_infected) + ".\n"
    else:
        stats_message += "Everyone was infected.\n"
    if nb_healed != 0:
        stats_message += "The total number of people who have been healed is: " + str(nb_healed) +".\n"
    else:
        stats_message += "No one was healed.\n"
    if nb_dead == 2500:
        stats_message += "Everyone died.\n"
    elif nb_dead != 0:
        stats_message += "The total number of people who have died due to the disease is: " + str(nb_dead) +".\n"
    else:
        stats_message += "No one died.\n"
    if nb_never_sick != 0:
        stats_message += str(nb_never_sick) + " people have never been contaminated.\n"
    else:
        stats_message += "Everyone has been contaminated.\n"
    return stats_message

def choose_and_display_end_message(grid, time_period, message_canvas):
    if check_dead(grid):
        message = (
        f"The virus killed everyone! RIP.\n" 
        f"{final_stats(grid)}" 
        f"The simulation has stopped after " f"{time_period}" f" days."
        )
    else:
        message = (
        f"No one is sick anymore! The simulation is over!\n" 
        f"{final_stats(grid)}" 
        f"The simulation has stopped after " f"{time_period}" f" days."
        )
    message_canvas.create_text(10, 10, text=message, font=("Helvetica", 12), fill="black", anchor="nw")

def update_deaths_over_time(nb_deaths, grid):
    deaths = 0
    for i in range (0,len(grid)):
        for j in range (0,len(grid[0])):
            if grid[i][j] == ' ':
                deaths += 1
    nb_deaths.append(deaths)

def update_healed_over_time(nb_healed, grid):
    healed = 0
    for i in range (0,len(grid)):
        for j in range (0,len(grid[0])):
            if grid[i][j] == '~':
                healed += 1
    nb_healed.append(healed)

def update_non_contaminated_people_over_time(nb_non_contaminated_people, grid):
    non_contaminated_people = 0
    for i in range (0,len(grid)):
        for j in range (0,len(grid[0])):
            if grid[i][j] == 'o':
                non_contaminated_people += 1
    nb_non_contaminated_people.append(non_contaminated_people)

def display_all_graph(nb_deaths, nb_non_contaminated_people, nb_healed, canvas, graph_frame):
    for widget in canvas.winfo_children():
        widget.destroy()
    x = [i for i in range(1,len(nb_deaths)+1)]

    fig, ax = plt.subplots(figsize=(3, 3))  # Adjust the size as needed
    ax.plot(x, nb_deaths, label="Number of deaths", color="black")  # Line plot
    ax.plot(x,nb_non_contaminated_people, label = " Number of non contaminated people", color = "#c1f5a6")
    ax.plot(x, nb_healed, label = "Number of healed people", color ="#a6d9f5")
    # Add labels and title
    ax.set_title("Deaths, People healed and \n Number of non-contaminated \n People Over Time")
    ax.set_xlabel("Time (in days)")
    ax.set_ylabel("Number of People")
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), shadow=True, ncol=3)
    
    # Adjust layout to prevent clipping of the legend
    fig.tight_layout(rect=[0, 0, 1, 0.9])  # Adjust the figure to make room for the legend

    # Addd the plot to the Tkinter window 
    graph_canvas = FigureCanvasTkAgg(fig, master=canvas)
    graph_canvas.draw()  # Render the plot
    graph_canvas.get_tk_widget().pack(side="top", fill="both", expand=True)  # Add the graph_canvas widget into the canvas area
    
def setup_legend(graph_frame):
    # Create a canvas for the legend under the graph
    legend_canvas = tk.Canvas(graph_frame, bg="white", height=50)
    legend_canvas.pack(side="bottom", fill="x")
    
    # Define the legend text
    legend_text = (
        "Number of deaths | black\n"
        "Number of healed people | #a6d9f5\n"
        "Number of non-contaminated people | #c1f5a6"
    )
    
    # Add the legend text to the legend_canvas
    legend_canvas.create_text(10, 10, text=legend_text, font=("Helvetica", 10), anchor="nw")

def main_menu():
    # Initialize Tkinter window
    window = tk.Tk()
    window.title("Pandemic Simulation Settings")

    # Variables for sliders
    contamination_rate = tk.DoubleVar(value=37)  # Default to 37%
    mortality_rate = tk.DoubleVar(value=29)     # Default to 29%
    mortality_time = tk.IntVar(value=2)        # Default to  days

    # Create sliders and labels
    tk.Label(window, text="Contamination Rate (%)").pack()
    tk.Scale(window, from_=0, to=100, orient=tk.HORIZONTAL, variable=contamination_rate).pack()

    tk.Label(window, text="Mortality Rate (%)").pack()
    tk.Scale(window, from_=0, to=100, orient=tk.HORIZONTAL, variable=mortality_rate).pack()

    tk.Label(window, text="Mortality Time (days)").pack()
    tk.Scale(window, from_=1, to=50, orient=tk.HORIZONTAL, variable=mortality_time).pack()

# Function to start the simulation
    def start_simulation():
        # Close the settings window
        window.destroy()
        # Call final_simulation with the chosen parameters
        final_simulation(
            contamination_rate.get(),
            mortality_rate.get(),
            mortality_time.get()
        )

    # Start button
    tk.Button(window, text="Start Simulation", command=start_simulation).pack()

    # Start the Tkinter event loop
    window.mainloop()

def final_simulation(contamination_rate, mortality_rate, mortality_time):        
    # Define update delay (the time we will wait for the user to see the current state of the spread before updating it) and tracking variables
    update_delay = 105  # in milliseconds
    time_period = 0     # initiate the time at 0
   
   # Canvas dimensions
    grid = init_grid()  # initial grid
    cell_size = 10
    grid_width = len(grid[0])
    grid_height = len(grid)
    canvas_width = cell_size * grid_width
    canvas_height = cell_size * grid_height
    
    # Set up the Tkinter window and frames
    window = tk.Tk()
    window.title("Pandemic Simulation")
    
    # Create a main frame for the entire interface
    main_frame = tk.Frame(window)
    main_frame.pack(fill="both", expand=True)

    # Create a frame for the graph (top right side)
    graph_frame = tk.Frame(main_frame, width=500, height=400, bg="white")
    graph_frame.grid(row=0, column=2, padx=0, pady=0, sticky="nsew")  # Place it in the top-right

    # Create a canvas for the graph
    graph_canvas = tk.Canvas(graph_frame, bg="white")
    graph_canvas.pack(fill="both", expand=True)

    # Create a frame for the grid display (center)
    grid_frame = tk.Frame(main_frame, width=canvas_width, height=canvas_height, bg="white")
    grid_frame.grid(row=0, column=1, padx=0, pady=0, sticky="nsew")

    # Create a canvas for the simulation grid
    simulation_canvas = tk.Canvas(grid_frame, width=canvas_width, height=canvas_height, bg="white")
    simulation_canvas.pack()
    
    # Create the legend once
    setup_legend(graph_frame)

    # Create a frame for the end message (below the grid)
    message_frame = tk.Frame(main_frame, bg="white")
    message_frame.grid(row=1, column=1, padx=0, pady=0, sticky="nsew")

    # Create a canvas for the end message
    message_canvas = tk.Canvas(message_frame, width=canvas_width, height=150, bg="white")
    message_canvas.pack()
    
    # Create a frame for the buttons (bottom-right)
    button_frame = tk.Frame(main_frame, bg="white")
    button_frame.grid(row=1, column=2, padx=10, pady=10, sticky="se")

    # Create pause and resume buttons
    def toggle_pause():
        if is_paused[0]:
            is_paused[0] = False
            pause_button.config(state="normal")  # Enable the pause button
            resume_button.config(state="disabled")  # Disable the resume button
        else:
            is_paused[0] = True
            pause_button.config(state="disabled")  # Disable the pause button
            resume_button.config(state="normal")  # Enable the resume button

    # Pause button
    pause_button = tk.Button(button_frame, text="Pause", command=toggle_pause)
    pause_button.pack(side="left", padx=5)

    # Resume button (initially disabled)
    resume_button = tk.Button(button_frame, text="Resume", command=toggle_pause, state="disabled")
    resume_button.pack(side="left", padx=5)

    # Configure column weights for layout management
    # main_frame.grid_columnconfigure(0, weight=1)  # Left side (empty for now)
    main_frame.grid_columnconfigure(0, weight=3)  # Grid in the center
    main_frame.grid_columnconfigure(1, weight=2)  # Graph on the right
    main_frame.grid_rowconfigure(0, weight=1)  # Row for the grid and graph
    main_frame.grid_rowconfigure(1, weight=0)  # Row for the end message

    # This ensures that the message appears just below the grid and does not stretch out.
    destiny_grid = create_empty_grid()
    is_paused = [False]
    
    #Define the data at the beginning for  the graphs:
    nb_deaths = []
    nb_non_contaminated_people = []
    nb_healed = []
    # Define the colors we will use to represent the different states of the people as a dictionary
    colors = {'o': "#c1f5a6", 'x': "#f5a6b5", '~': "#a6d9f5", ' ': "white"}
    time_period += 1
    # update grid at each iteration
    
    
    def update_grid():
        nonlocal grid, destiny_grid, update_delay, time_period
    
        if is_paused[0]:
            window.after(update_delay, update_grid)
            return


        grid = contaminate_people(grid,contamination_rate)  # apply contamination
            
        destiny_grid = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate) # update destiny grid
        for row_nb in range (0,len(grid)):
            for column_nb in range (0,len(grid[0])):
                if destiny_grid[row_nb][column_nb] == time_period:
                    grid[row_nb][column_nb] = ' '       # ' ' =  dead
                if destiny_grid[row_nb][column_nb] == - time_period:
                    grid[row_nb][column_nb] = '~'       # '~' = healed (can't contaminate anymore)
        
        # Clear the canvas for the next display of the spread of the disease
        simulation_canvas.delete("all")
        time_period += 1
        # update graphs 
        update_deaths_over_time(nb_deaths,grid)
        update_non_contaminated_people_over_time(nb_non_contaminated_people,grid)
        update_healed_over_time(nb_healed,grid)
        display_all_graph(nb_deaths, nb_non_contaminated_people, nb_healed , graph_canvas, graph_frame)
        # Draw the updated grid in colors
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                x1, y1 = j * cell_size, i * cell_size   #j*cell_size = where the pixel start =x1, same logic for the other coordinates
                x2, y2 = x1 + cell_size, y1 + cell_size
                simulation_canvas.create_oval(x1, y1, x2, y2, fill=colors[cell], outline = "white")
                if cell == 'x':
                    simulation_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="🦠", font=("Arial", int(cell_size / 1.1)))
                elif cell == ' ':
                    simulation_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="💀", font=("Arial", int(cell_size / 1.1)))
                elif cell == '~':
                    simulation_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="😊", font=("Arial", int(cell_size / 1.1)))
                else:
                    simulation_canvas.create_text((x1 + x2) / 2, (y1 + y2) / 2, text="👤", font=("Arial", int(cell_size / 1.1)))
        #check end conditions
        if check_there_is_one_sick(grid):
            window.after(update_delay, update_grid)  # Continue updating the grid after the update_delay of waiting time
        if not check_there_is_one_sick(grid):
            # Call the end message if the simulation is over
            choose_and_display_end_message(grid, time_period, message_canvas)
            
    window.after(update_delay,update_grid)
    
# Run the simulation
def destroy_all_tk_windows():
    """
    Safely destroys all Tkinter windows currently open on the computer.
    """
    if tk._default_root is not None:  # Check if there is a root window
        for window in list(tk._default_root.children.values()):  # Iterate over child windows
            window.destroy()
        tk._default_root.destroy()  # Destroy the main root window
destroy_all_tk_windows()
main_menu()
