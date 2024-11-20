# Colormode

import random as rd
import tkinter as tk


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


# One person is randomly contaminated
def random_contamination(grid):
    x = rd.randint(0, len(grid) - 1)
    y = rd.randint(0, len(grid[0]) - 1)
    grid[x][y] = 'x'
    return grid


# Create the initial grid
def init_grid():
    grid = random_contamination(create_grid())
    return grid


# Find the contaminated people
def find_contaminated_people(grid):
    contaminated_people = []
    for row in range(len(grid)):
        for element in range(len(grid[0])):
            if grid[row][element] == 'x':
                contaminated_people_coordinates = (row, element)
                contaminated_people.append(contaminated_people_coordinates)
    return contaminated_people


# Contaminate people
def contaminate_people(grid, contamination_rate):
    list_contaminated = find_contaminated_people(grid)  # Get the contaminated people once
    for x, y in list_contaminated:  # Loop through all contaminated people
        if x - 1 >= 0 and grid[x - 1][y] != '~' and grid[x - 1][y] != ' ':
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x - 1][y] = 'x'
        if y - 1 >= 0 and grid[x][y - 1] != '~' and grid[x][y - 1] != ' ':
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x][y - 1] = 'x'
        if x + 1 < len(grid) and grid[x + 1][y] != '~' and grid[x + 1][y] != ' ':
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x + 1][y] = 'x'
        if y + 1 < len(grid[0]) and grid[x][y + 1] != '~' and grid[x][y + 1] != ' ':
            if rd.uniform(0, 100) <= contamination_rate:
                grid[x][y + 1] = 'x'
    return grid


# Check if there's at least one sick person
def check_there_is_one_sick(grid):
    count_sick = 0
    for row in grid:
        for element in row:
            if element == 'x':
                count_sick += 1
    return count_sick > 0


# Check if the whole population is dead
def check_dead(grid):
    count_dead = 0
    for row in grid:
        for element in row:
            if element == ' ':
                count_dead += 1
    return count_dead == len(grid) * len(grid[0])


# Decide whether a person dies or heals
def destiny(x, y, grid, mortality_rate):
    if grid[x][y] == 'x':
        return rd.uniform(0, 100) < mortality_rate  # True if they die, False if they heal


# Create a destiny grid
def create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate):
    time_of_death = time_period + mortality_time
    time_of_heal = -(time_period + mortality_time)
    for row_nb in range(len(destiny_grid)):
        for column_nb in range(len(destiny_grid[0])):
            if grid[row_nb][column_nb] == 'x' and destiny_grid[row_nb][column_nb] == ' ':
                if destiny(row_nb, column_nb, grid, mortality_rate):
                    destiny_grid[row_nb][column_nb] = time_of_death
                else:
                    destiny_grid[row_nb][column_nb] = time_of_heal
    return destiny_grid


# Final statistics function
def final_stats(grid):
    nb_dead = sum(row.count(' ') for row in grid)
    nb_healed = sum(row.count('~') for row in grid)
    nb_never_sick = sum(row.count('o') for row in grid)
    nb_infected = nb_healed + nb_dead

    stats = []
    if nb_infected != len(grid) * len(grid[0]):
        stats.append(f"The total number of people who have been infected is: {nb_infected}")
    else:
        stats.append("Everyone was infected.")
    if nb_healed != 0:
        stats.append(f"The total number of people who have been healed is: {nb_healed}")
    else:
        stats.append("No one was healed.")
    if nb_dead == len(grid) * len(grid[0]):
        stats.append("Everyone died.")
    elif nb_dead != 0:
        stats.append(f"The total number of people who have died due to the disease is: {nb_dead}")
    else:
        stats.append("No one died.")
    if nb_never_sick != 0:
        stats.append(f"{nb_never_sick} people have never been contaminated.")
    else:
        stats.append("Everyone has been contaminated.")
    return stats


# Display the grid with dynamic updates
def display_grid_with_dynamic_updates(grid, contamination_rate, mortality_rate, mortality_time):
    root = tk.Tk()
    root.title("Pandemic Simulation")

    # Canvas dimensions
    cell_size = 8  # Smaller cells for final grid
    grid_width = len(grid[0])
    canvas_width = cell_size * grid_width
    canvas_height = 600  # Larger height for stats and messages

    # Create a canvas
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="white")
    canvas.pack()

    # Define update delay and tracking variables
    update_delay = 100  # milliseconds
    time_period = 0
    destiny_grid = create_empty_grid()

    def draw_grid(grid, offset_y=0):
        colors = {"o": "#c1f5a6", "x": "#f5a6b5", "~": "#a6d9f5", " ": "white"}
        for i, row in enumerate(grid):
            for j, cell in enumerate(row):
                x1, y1 = j * cell_size, i * cell_size + offset_y
                x2, y2 = x1 + cell_size, y1 + cell_size
                canvas.create_oval(x1, y1, x2, y2, fill=colors[cell])

    def update_grid():
        nonlocal time_period, grid, destiny_grid

        # Apply contamination
        grid = contaminate_people(grid, contamination_rate)

        # Update destiny grid
        destiny_grid = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate)

        # Apply effects of destiny (death or healing)
        for row_nb in range(len(grid)):
            for column_nb in range(len(grid[0])):
                if destiny_grid[row_nb][column_nb] == time_period:
                    grid[row_nb][column_nb] = ' '  # Dead
                if destiny_grid[row_nb][column_nb] == -time_period:
                    grid[row_nb][column_nb] = '~'  # Healed

        # Clear the canvas
        canvas.delete("all")

        # Draw the updated grid
        draw_grid(grid)

        # Check end conditions
        if check_dead(grid):
            display_end_message("The virus killed everyone! RIP", final_stats(grid), time_period)
            return
        if not check_there_is_one_sick(grid):
            display_end_message("No one is sick! The simulation is over!", final_stats(grid), time_period)
            return

        # Increment time period and schedule next update
        time_period += 1
        root.after(update_delay, update_grid)

    def display_end_message(message, stats, time_period):
        canvas.delete("all")

        # Draw the final grid in the upper part
        final_grid_offset_y = 10
        draw_grid(grid, offset_y=final_grid_offset_y)

        # Display stats and message below
        stats_text = (
            f"{message}\n\n" +
            "\n".join(stats) +
            f"\n\nThe simulation stopped after {time_period} hours."
        )
        text_x = canvas_width // 2
        text_y = len(grid) * cell_size + 50
        canvas.create_text(
            text_x,
            text_y,
            text=stats_text,
            font=("Arial", 12),
            fill="black",
            anchor="n",
            width=canvas_width - 20
        )

    update_grid()  # Start the update loop
    root.mainloop()


# Final simulation function
def final_simulation():
    grid = init_grid()
    mortality_rate = float(input("Enter the mortality rate of the virus (a number between 1 and 100): "))
    contamination_rate = float(input("Enter the contamination rate of the virus (a number between 1 and 100): "))
    mortality_time = int(input("Enter the mortality time of the virus (a number between 1 and 100): "))

    display_grid_with_dynamic_updates(grid, contamination_rate, mortality_rate, mortality_time)


# Run the simulation
final_simulation()