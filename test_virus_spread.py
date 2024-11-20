from pytest import *
from virus_spread import create_grid



def test_create_grid():
    grid = create_grid()
    assert len(grid) == 50
    assert len(grid[0]) == 50
    for row in grid:
        assert all([e == 'o' for e in row])
    
