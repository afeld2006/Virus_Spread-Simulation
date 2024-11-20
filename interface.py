import tkinter as tk

# Represent the people by colored circles
# j'ai enelve ca comme variables dans la fonction apres pour faire un test: contamination_rate, mortality_rate, update_delay=500
def display_grid_with_circles(grid):
    # Create the Tkinter window
    root = tk.Tk()
    root.title("Virus Spread Simulation")

    canvas_width = 750
    cell_size = canvas_width // len(grid) 
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_width, bg="white")
    canvas.pack()

    # def update_grid():
    #     # Apply contamination and mortality progression
    #     contaminate_people(grid, contamination_rate)
    #     destiny(grid, mortality_rate)
        
    #     # Draw the updated grid
    #     canvas.delete("all")  # Clear the canvas
    #     for i, row in enumerate(grid):
    #         for j, element in enumerate(row):
    #             x1, y1 = j * cell_size, i * cell_size
    #             x2, y2 = x1 + cell_size, y1 + cell_size
    #             color = {"o": "#5ded58", "x": "#eb3838", "~": "#3734e3", " ": "white"}.get(element, "gray")
    #             canvas.create_oval(x1, y1, x2, y2, fill=color)

        # Continue updating the grid
        # root.after(update_delay, update_grid)

    # update_grid()  # Start the update loop
    root.mainloop()

# # Get user inputs
# contamination_rate = read_contamination_rate()
# mortality_rate = read_mortality_rate()

# # Display the initial grid and start dynamic updates
# initial_grid = init_grid()
# display_grid_with_circles(initial_grid, contamination_rate, mortality_rate)
