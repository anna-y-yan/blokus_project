"""
TUI for Blokus
"""
import sys
from typing import Optional, Any
import random

from colorama import Fore, Style

from fakes import BlokusStub, BlokusFake
from shape_definitions import ShapeKind

Point = tuple[int, int]

def print_board(blokus: BlokusFake) -> None:
    """
    Prints the board to the screen

    Inputs:
        blokus: The blokus game to print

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
            #print empty squares, start positions, and current pending piece
            if v is None:
                if (r, c) in board_start_pos:
                    crow += Fore.BLUE + Style.BRIGHT + " ● "
                #elif (r, c) is in pending piece squares
                else:
                    crow += "   "
            #print played pieces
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

def print_player_pieces(blokus) -> None:
    """
    Prints each player's piece summary to the screen

    Inputs:
        blokus: The blokus game

    Returns: None, prints piece summary
    """
    colors = [Fore.RED, Fore.YELLOW]
    for player in range(1, blokus.num_players + 1):
        pieces = ""
        for kind in ShapeKind:
            if kind in blokus.remaining_shapes(player):
                pieces += colors[player - 1] + Style.BRIGHT + kind.value + " "
            else:
                pieces += Fore.BLACK + Style.BRIGHT + kind.value + " "
        pieces += "\n"
        print(pieces)

def print_current_player(blokus) -> None:
    """
    Prints the current player

    Inputs:
        blokus: The blokus game

    Returns: None, prints current player
    """
    print(Fore.BLUE + Style.NORMAL + f"Current Player : {blokus.curr_player}")

def get_pending_piece(blokus) -> ShapeKind:
    """
    Selects and returns the pending piece for the current player

    Inputs:
        blokus: The blokus game

    Returns: [ShapeKind] The pending piece
    """
    pending_piece = random.choice(blokus.remaining_shapes(blokus.curr_player))
    return pending_piece

def place_pending_piece(blokus) -> None:
    pending_piece: ShapeKind = get_pending_piece(blokus)
    blokus.maybe_place(pending_piece)


if __name__ == '__main__':
    blokus: BlokusStub

    if len(sys.argv) == 2:
        if sys.argv[1] == "duo":
            num_players = 2
            board_size = 14
            start_pos = {(4, 4), (9, 9)}
            blokus = BlokusFake(2, board_size, start_pos)
        elif sys.argv[1] == "mono":
            num_players = 1
            board_size = 11
            start_pos = {(5, 5)}
        else:
            num_players = 2
            board_size = int(sys.argv[1])
            start_pos: set[Point] = {(0, 0), (0, board_size - 1),
                                    (board_size - 1, 0),
                                    (board_size - 1, board_size - 1)}
        blokus = BlokusFake(num_players, board_size, start_pos)
        print_board(blokus)
        print_player_pieces(blokus)
        print_current_player(blokus)
    else:
        print("Usage: python3 src/tui.py BOARD_SIZE")