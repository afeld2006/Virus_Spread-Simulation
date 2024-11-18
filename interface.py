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


# Represent the people by colored circles
def display_grid_with_circles(grid):
    # Create the Tkinter window
    root = tk.Tk()
    root.title("Virus Spread Simulation")

    # Set canvas dimensions
    canvas_width = 500
    canvas_height = 500

    # Calculate the size of each cell
    cell_size = canvas_width // len(grid)

    # Create a canvas to draw the circles
    canvas = tk.Canvas(root, width=canvas_width, height=canvas_height, bg="white")
    canvas.pack()

    # Loop through the grid with indices
    for i, row in enumerate(grid):  # i is the row index
        for j, element in enumerate(row):  # j is the column index
            # Calculate the coordinates of the circle
            x1 = j * cell_size
            y1 = i * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size

            # Determine the color based on the grid element
            if element == 'o':
                color = "green"
            elif element == 'x':
                color = "red"
            elif element == '~':
                color = "blue"
            elif element == ' ':
                color = "white"
            else:
                color = "gray"

            # Draw the circle (oval) on the canvas
            canvas.create_oval(x1, y1, x2, y2, fill=color, outline="black")

    # Run the Tkinter main loop to display the window
    root.mainloop()

    
display_grid_with_circles(create_grid())