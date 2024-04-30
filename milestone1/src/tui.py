"""
TUI for Blokus
"""
import sys
import time
from typing import Optional

import click
from colorama import Fore, Style

from fakes import BlokusStub
from shape_definitions import ShapeKind

Cell = Optional[tuple[int, ShapeKind]]
Grid = list[list[Cell]]

def print_board() -> None:
    """
    Prints the board to the screen

    Inputs:
        grid: The board to print

    Returns: None
    """
    size = int(sys.argv[1])
    start_pos = {(0,0), (1,1)}
    blokus = BlokusStub(2, size, start_pos)
    grid = blokus.grid
    nrows = len(grid)
    ncols = len(grid[0])
    
    #Makes the top row 
    print("┌" + ("───┬" * (ncols-1)) + "───┐")

    for r in range(nrows):
        crow = "|"
        for c in range(ncols):
            v = grid[r][c]
            if (r, c) in blokus.start_positions:
                crow += " ● "
            elif v is None:
                crow += "   "
            crow += "|"
        print(crow)
        
        if r < nrows - 1:
            print("├" + ("───┼" * (ncols-1)) + "───┤")
        else:
            print("└" + ("───┴" * (ncols-1)) + "───┘")

if __name__ == "__main___":
    print_board()
