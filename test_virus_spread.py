from pytest import *
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout

#Feature 1

from virus_spread import create_grid
from virus_spread import create_empty_grid
from virus_spread import random_contamination
from virus_spread import init_grid
from virus_spread import grid_to_string
from virus_spread import find_contaminated_people
from virus_spread import contaminate_people
from virus_spread import read_mortality_rate
from virus_spread import read_contamination_rate
from virus_spread import read_mortality_time
from virus_spread import check_there_is_one_sick
from virus_spread import check_dead
from virus_spread import destiny
from virus_spread import create_destiny_grid
from virus_spread import final_stats
from virus_spread import end_message_all_death
from virus_spread import end_message
from virus_spread import end_message_no_sick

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

def test_contaminate_people_everyone():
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

def test_contaminate_people_nobody():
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

# def test_read_contamination_rate(): #The test mocks a valid input
#     with patch('builtins.input', return_value="34,5"):
#         result = read_contamination_rate()
#         assert result == 34,5
        
def test_read_contamination_rate_invalid_then_valid(): #The test mocks an invalid input 
    with patch('builtins.input', side_effect=["nzeud", "5"]):
        result = read_contamination_rate()
        assert result == 5
             
def test_read_mortality_time(): #The test mocks an invalid input
    with patch ('builtins.input', side_effect=["3,4", "gdy", "4"]):
        result = read_mortality_time()
        assert result == 4
        
#Feature 3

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
    mortality_rate = 100
    with patch('random.uniform', return_value = 60):
        result = destiny(mortality_rate)
        assert result == True

def test_create_destiny_grid():
    grid = [['x', 'x', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    destiny_grid = [[3, ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    new_grid = [[3, 4, ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    mortality_time = 3
    mortality_rate = 100
    time_period = 1
    with patch('random.uniform', return_value = 60):
        result = create_destiny_grid(destiny_grid, grid, time_period, mortality_time, mortality_rate)
        assert result == new_grid
        

def test_final_stats():
    grid = [
        ['o', '~', ' '],
        ['o', 'o', 'o'],
        ['~', ' ', '~']
    ]
    expected_output = (
        "The total number of people who have been infected is: 5\n"
        "The total number of people who have been healed is: 3\n"
        "The total number of people who have died due to the disease is: 2\n"
        "4 people have never been contaminated.\n"
    )
    with StringIO() as buf, redirect_stdout(buf):
        final_stats(grid)
        output = buf.getvalue()
    assert output == expected_output

def test_end_message_all_death():
    grid = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    time_period = 48
    expected_output = (
       "The virus killed everyone! RIP\n"
       "The total number of people who have been infected is: 9\n"
       "No one was healed.\n"
       "The total number of people who have died due to the disease is: 9\n"
       "Everyone has been contaminated.\n"
       "The simulation has stopped after 48 hours.\n"
    )
    with StringIO() as buf, redirect_stdout(buf):
        end_message_all_death(grid, time_period)
        output = buf.getvalue()
    assert output == expected_output
 
def test_end_message():
    grid = [
        ['o', '~', ' '],
        ['o', 'o', 'o'],
        ['~', ' ', '~']
    ]
    time_period = 2
    expected_output = (
        " o ~  \n"
        " o o o\n"
        " ~   ~\n"
        "\n"
        "The total number of people who have been infected is: 5\n"
        "The total number of people who have been healed is: 3\n"
        "The total number of people who have died due to the disease is: 2\n"
        "4 people have never been contaminated.\n"
        "The simulation has stopped after 2 hours.\n" 
    )
    with StringIO() as buf, redirect_stdout(buf):
        end_message(grid, time_period)
        output = buf.getvalue()
    assert expected_output == output

def test_end_message_no_sick():
    grid = [
        ['o', '~', ' '],
        ['o', 'o', 'o'],
        ['~', ' ', '~']
    ]
    time_period = 2
    expected_output = (
        " o ~  \n"
        " o o o\n"
        " ~   ~\n"
        "\n"
        "No one is sick! The simulation is over!\n"
        "The total number of people who have been infected is: 5\n"
        "The total number of people who have been healed is: 3\n"
        "The total number of people who have died due to the disease is: 2\n"
        "4 people have never been contaminated.\n"
        "The simulation has stopped after 2 hours.\n"
    )
    with StringIO() as buf, redirect_stdout(buf):
        end_message_no_sick(grid, time_period)
        output = buf.getvalue()
    print(f"Actual Output:\n{output}")
    assert expected_output == output
