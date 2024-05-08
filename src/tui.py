"""
TUI for Blokus
"""
import sys
from typing import Optional

from colorama import Fore, Style

from fakes import BlokusStub, BlokusFake
from shape_definitions import ShapeKind

Point = tuple[int, int]

def print_board(blokus: BlokusFake) -> None:
    """
    Prints the board to the screen

    Inputs:
        blockus: The blokus game to print

    Returns: None, prints board
    """
    grid = blokus.grid
    board_start_pos = blokus.start_positions
    nrows = len(grid)
    ncols = len(grid[0])

    #Makes the top row 
    print(Fore.BLUE + "┌" + ("───┬" * (ncols-1)) + "───┐")

    for r in range(nrows):
        crow = "|"
        for c in range(ncols):
            v = grid[r][c]
            if v is None:
                if (r, c) in board_start_pos:
                    crow += Fore.BLUE + Style.BRIGHT + " ● "
                else:
                    crow += "   "
            else:
                player, piece_shape = v
                if player == 1:
                    crow += Fore.RED + Style.BRIGHT + " █ "
                if player == 2:
                    crow += Fore.YELLOW + Style.BRIGHT + " █ "
            crow += Fore.BLUE + Style.NORMAL + "|"
        print(crow)
        if r < nrows - 1:
            print(Fore.BLUE + "├" + ("───┼" * (ncols-1)) + "───┤")
        else:
            print(Fore.BLUE + "└" + ("───┴" * (ncols-1)) + "───┘")

if __name__ == '__main__':
    blokus: BlokusStub

    if len(sys.argv) == 2:
        board_size = int(sys.argv[1])
        start_pos: set[Point] = {(0, 0), (0, board_size - 1),
                                 (board_size - 1, 0),
                                 (board_size - 1, board_size - 1)}
        blokus = BlokusFake(2, board_size, start_pos)
        print_board(blokus)
    else:
        print("Usage: python3 src/tui.py BOARD_SIZE")