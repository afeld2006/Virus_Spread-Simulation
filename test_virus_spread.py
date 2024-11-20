from pytest import *
from unittest.mock import patch

#Feature 1

from virus_spread import create_grid
from virus_spread import create_empty_grid
from virus_spread import random_contamination
from virus_spread import init_grid
from virus_spread import grid_to_string
from virus_spread import find_contaminated_people
from virus_spread import contaminate_people

def test_create_grid():
    grid = create_grid()
    assert len(grid) == 50
    assert len(grid[0]) == 50
    for row in grid:
        assert all([e == 'o' for e in row])
    
def test_create_empty_grid():
    grid = create_empty_grid()
    assert len(grid) == 50
    assert len(grid[0]) == 50
    for row in grid:
        assert all([e == ' ' for e in row])
        
def test_random_contamination():
    grid = [
        ['o', 'o', 'o'],
        ['o', 'o', 'o'],
        ['o', 'o', 'o']
    ]
    result = random_contamination(grid)
    flat_grid = [cell for row in result for cell in row]
    assert flat_grid.count('x') == 1, "La grille doit contenir exactement une cellule contaminée."
    assert flat_grid.count('o') == len(flat_grid) - 1, "Toutes les autres cellules doivent rester inchangées."  
    
def test_init_grid():
    grid = init_grid()
    flat_grid = [cell for row in grid for cell in row]
    assert flat_grid.count('x') == 1
    assert flat_grid.count('o') == len(flat_grid) - 1

def test_grid_to_string():
    grid = [
        ['o', 'x', 'o'],
        ['o', 'o', 'o'],
        ['x', 'o', 'x']
    ]
    expected_output = (
        " o x o\n"
        " o o o\n"
        " x o x\n"
    )
    result = grid_to_string(grid)
    assert result == expected_output, f"Expected:\n{expected_output}\nGot:\n{result}"

def test_find_contaminated_people():
    grid = [
        ['o', 'x', 'o'],
        ['o', 'o', 'o'],
        ['o', 'o', 'x']
    ]
    assert find_contaminated_people(grid) == [(0, 1), (2, 2)]

def test_contaminate_people():
    grid = [
        ['o', 'o', 'o'],
        ['o', 'x', 'o'],
        ['~', 'o', ' ']
    ]
    contamination_rate = 100  
    expected_grid = [
        ['o', 'x', 'o'],  
        ['x', 'x', 'x'],  
        ['~', 'x', ' ']  
    ]
    with patch('random.uniform', return_value=10): 
        result = contaminate_people(grid, contamination_rate)
    assert result == expected_grid

def test_contaminate_people():
    grid = [
        ['o', 'o', 'o'],
        ['o', 'x', 'o'],
        ['~', 'o', ' ']
    ]
    contamination_rate = 0  
    expected_grid = [
        ['o', 'o', 'o'],  
        ['o', 'x', 'o'], 
        ['~', 'o', ' ']   
    ]
    with patch('random.uniform', return_value=90):  
        result = contaminate_people(grid, contamination_rate)
    assert result == expected_grid
    
    
#Feature 2
from virus_spread import read_mortality_rate
from virus_spread import read_contamination_rate
from virus_spread import read_mortality_time

def test_read_mortality_rate(): #The test mocks a valid input
    with patch('builtins.input', return_value="45.5"):
        result = read_mortality_rate()
        assert result == 45.5

def test_read_mortality_rate_invalid_then_valid(): #The test mocks an invalid input
    with patch('builtins.input', side_effect=["zcvz", "30"]):
        result = read_mortality_rate()
        assert result == 30

def test_read_mortality_rate_edge_case(): #The test mocks an edge value
    with patch('builtins.input', return_value="100"):
        result = read_mortality_rate()
        assert result == 100

def test_read_contamination_rate(): #The test mocks a valid input
    with patch('builtins.input', return_value="34,5"):
        result = read_contamination_rate()
        assert result == 34,5
        
def test_read_contamination_rate(): #The test mocks an invalid input 
    with patch('builtins.input', side_effect=["nzeud", "5"]):
        result = read_contamination_rate()
        assert result == 5
             
def test_read_mortality_time(): #The test mocks an invalid input
    with patch ('builtins.input', side_effect=["3,4", "gdy", "4"]):
        result = read_mortality_time()
        assert result == 4
        
#Feature 3

from virus_spread import check_there_is_one_sick
from virus_spread import check_dead
from virus_spread import destiny
from virus_spread import create_destiny_grid
from virus_spread import final_simulation

def test_check_there_is_one_sick():
    grid_sick = [['x', ' ', ' '], ['x', ' ', ' '], ['x', ' ', ' ']]
    grid_no_sick = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    result = check_there_is_one_sick(grid_sick)
    assert result == True
    result = check_there_is_one_sick(grid_no_sick)
    assert result == False

def test_check_dead():
    grid_alive = [['x', ' ', ' '], ['x', ' ', ' '], ['x', ' ', ' ']]
    grid_dead = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    result = check_dead(grid_alive)
    assert result == False
    result = check_dead(grid_dead)
    assert result == True 
    
def test_destiny():
    grid = [['x', ' ', ' '], ['x', ' ', ' '], ['x', ' ', ' ']]
    x = 0
    y = 0
    mortality_rate = 100
    
import pytest
from unittest.mock import patch

from virus_spread import create_destiny_grid

def mock_destiny(row_nb, column_nb, grid, mortality_rate):
    if (row_nb + column_nb) % 2 == 0:  
        return True 
    return False  

def test_create_destiny_grid():
    grid = [
        ['o', 'o', 'o'],
        ['o', 'x', 'o'],
        ['o', 'o', 'x']
    ]
    destiny_grid = [
        [' ', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]
    time_period = 5
    mortality_time = 3
    mortality_rate = 50  

    expected_destiny_grid = [
        [' ', ' ', ' '],  
        [8, ' ', ' '],    
        [' ', 8, ' ']     
    ]
    with patch('virus_spread.destiny', side_effect=mock_destiny):
        result = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate)
    assert result == expected_destiny_grid, f"Expected:\n{expected_destiny_grid}\nGot:\n{result}"