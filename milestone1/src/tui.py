"""
TUI for Blokus
"""
import sys
from typing import Optional

from colorama import Fore, Style

from fakes import BlokusStub
from shape_definitions import ShapeKind

Cell = Optional[tuple[int, ShapeKind]]
Grid = list[list[Cell]]

def print_board(blokus) -> None:
    """
    Prints the board to the screen

    Inputs:
        blockus: The blokus game to print

    Returns: None, prints board
    """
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
    if len(sys.argv) == 2:
        size = int(sys.argv[1])
        start_pos = {(0,0), (1,1)}
        blokus = BlokusStub(2, size, start_pos)
        print_board(blokus)
    else:
        print("Usage: python3 src/tui.py BOARD_SIZE")
    
