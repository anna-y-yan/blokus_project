"""
TUI for Blokus
"""
import sys
from typing import Optional

from colorama import Fore, Style

from fakes import BlokusStub
from shape_definitions import ShapeKind


def print_board(blokus: BlokusStub) -> None:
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
            #v = grid[r][c]
            v = None
            if v is None:
                crow += "   "
            crow += "|"
        print(crow)
        if r < nrows - 1:
            print("├" + ("───┼" * (ncols-1)) + "───┤")
        else:
            print("└" + ("───┴" * (ncols-1)) + "───┘")

if __name__ == '__main__':
    blokus: BlokusStub

    print("name == main")

    if len(sys.argv) == 2:
        board_size = int(sys.argv[1])
        start_pos = set()
        blokus = BlokusStub(2, board_size, start_pos)
        print_board(blokus)
    else:
        print("Usage: python3 src/tui.py BOARD_SIZE")