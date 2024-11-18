#This file represents the tests for all of our functions
import pytest

#test for the function create_grid
def test_create_grid():
    grid = create_grid()
    # Check if the grid is a 50x50 list
    assert len(grid) == 50  # There should be 50 rows
    assert len(grid[0]) == 50  # There should be 50 columns in each row

    # Check if all cells are initialized to 'o' (healthy people)
    for row in grid:
        for element in row:
            assert element == 'o'  # Each cell should contain 'o'


rd.seed(42)

def test_random_contamination():
    grid = create_grid()
    
    contaminated_grid = random_contamination(grid)
    
    assert len(contaminated_grid) == 50
    assert len(contaminated_grid[0]) == 50
    
    contaminated_count = sum(row.count('x') for row in contaminated_grid)
    assert contaminated_count == 1  # Only one 'x' should be in the grid
    
    healthy_count = sum(row.count('o') for row in contaminated_grid)
    assert healthy_count == 2499  # 2500 total cells - 1 contaminated = 2499 healthy cells


#test for the function 
rd.seed(42)  

def test_init_grid():
    grid = init_grid()
    
    assert len(grid) == 50  # There should be 50 rows
    assert len(grid[0]) == 50  # There should be 50 columns in each row
    
    contaminated_count = sum(row.count('x') for row in grid)
    assert contaminated_count == 1  # There should be exactly one 'x'
    
    healthy_count = sum(row.count('o') for row in grid)
    assert healthy_count == 2499  # 2500 total cells - 1 contaminated = 2499 healthy cells