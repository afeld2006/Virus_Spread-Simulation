from Virus_spread import *
import tkinter as tk

#run the game in a tkinter window
def show_grid_in_tkinter():
    grid = init_grid()
    grid_string = grid_to_string(grid)

    # Create the tkinter window
    root = tk.Tk()
    root.title("Grid Display")

    # Create a Label widget with the grid string
    label = tk.Label(root, text=grid_string, font=("Courier", 12), justify="left")
    label.pack(padx=10, pady=10)

    # Run the tkinter main loop
    root.mainloop()

# Call the function to display the grid
show_grid_in_tkinter()

#represent the people by coloured circles
def display_grid_with_circles(grid):
    root = tk.Tk()
    root.title("Virus Spread Simulation")
    canvas_width = 500
    canvas_height = 500
    cell_size = canvas_width // len(grid)
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="white")
    canvas.pack()
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            x1 = j * cell_size
            y1 = i * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            if grid[i][j] == 'o':
                color = "green"
            elif grid[i][j] == 'x':
                color = "red"
            elif grid[i][j] == '~':
                color = "blue"
            elif grid[i][j] == ' ':
                color = "white"
            else:
                color = "gray"
            canvas.create_oval(x1, y1, x2, y2, fill=color, outline="black")
    root.mainloop()