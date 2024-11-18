def init_grid():
    grid = []
    j = 0
    for i in range (0,25):
        row=[]
        while j < 20:
            row.append('X')
            grid.append(row)
            j+=1
    return grid

# print(init_grid())

def grid_to_string(grid):
    grid_display = ''
    for row in grid:
        for element in row:
            tile = ' ' + element
            grid_display = grid_display + tile
        grid_display = grid_display +'\n'
    return grid_display

print(grid_to_string(init_grid()))


