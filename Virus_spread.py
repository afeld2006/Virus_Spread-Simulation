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

# print(create_grid())

#One person is contaminated in the string
def random_contamination(grid):
    x = rd.randint(0, len(grid))
    y = rd.randint(0, len(grid))
    grid[x][y] = 'x'
    return grid

print



def grid_to_string(grid):
    grid_display = ''
    for row in grid:
        for element in row:
            tile = ' ' + element
            grid_display = grid_display + tile
        grid_display = grid_display +'\n'
    return grid_display

print(grid_to_string(create_grid()))

