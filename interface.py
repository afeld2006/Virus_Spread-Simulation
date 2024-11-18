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
