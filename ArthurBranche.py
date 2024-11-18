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


#contamination spread function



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


