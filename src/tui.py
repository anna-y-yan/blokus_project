"""
TUI for Blokus
"""
import sys
from typing import Optional, Any
import random
import curses

from colorama import Fore, Style

from fakes import BlokusStub, BlokusFake
from shape_definitions import ShapeKind
from piece import Piece, Shape

Point = tuple[int, int]

ESC = 27
ENTER_KEYS = [10, 13]
ARROW_KEYS = [curses.KEY_LEFT, curses.KEY_RIGHT, curses.KEY_UP, curses.KEY_DOWN]
curses.set_escdelay(25)

def main() -> None:
    curses.wrapper(_main)

def _main(screen: Any) -> None:

    # Color 0 is defined as WHITE on BLACK
    # And we can define additional colors:
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_BLACK)

    tui = TUI(screen)

    while True:
        pending_shapekind, pending_piece, pending_shape = tui.get_pending_piece()
        tui.print_board(pending_shape)
        tui.print_player_pieces()
        tui.print_current_player()

        c = screen.getch()  # Get a single character
        if c == ESC:
            screen.addstr("\nThanks for visiting! Press any key to exit.\n")
            screen.getch()
            break  # Exit the while loop

        elif c in ARROW_KEYS:
            tui.move_piece(pending_shape, c)
            tui.print_board(pending_shape)
            tui.print_player_pieces
            tui.print_current_player()

        elif c in ENTER_KEYS:
            #tui.place_pending_piece()
            #tui.print_board()  #print new state of the board
            #tui.print_player_pieces
            #tui.print_current_player()
            pass

class TUI:
    def __init__(self, screen):
        if len(sys.argv) == 2:
            if sys.argv[1] == "duo":
                num_players = 2
                board_size = 14
                start_pos = {(4, 4), (9, 9)}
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
            self.blokus = blokus
        else:
            self._print("Usage: python3 src/tui.py BOARD_SIZE", 4)
        
        self.screen = screen

    def print_board(self, pending_shape) -> None:
        """
        Prints the board to the screen

        Inputs:
            blokus: The blokus game to print

        Returns: None, prints board
        """
        blokus = self.blokus
        grid = blokus.grid
        board_start_pos = blokus.start_positions
        nrows = len(grid)
        ncols = len(grid[0])

        #Makes the top row 
        self._print("┌" + ("───┬" * (ncols-1)) + "───┐\n", 1)

        for r in range(nrows):
            self._print("|", 1)
            for c in range(ncols):
                v = grid[r][c]
                #print start positions, current pending piece, empty squares
                if v is None:
                    if (r, c) in board_start_pos:
                        self._print(" * ", 1)
                    elif (r, c) in pending_shape.squares:
                        self._print(" # ", 1)
                    else:
                        self._print("   ", 1)
                
                #print played pieces
                else:
                    player, piece_shape = v
                    if player == 1:
                        self._print(" # ", player + 1) #player 1 has color 2, player 2 has color 3 ... etc.
                    if player == 2:
                        self._print(" # ", player + 1)
                self._print("|", 1)
            self._print("\n", 1)
            if r < nrows - 1:
                self._print("├" + ("───┼" * (ncols-1)) + "───┤\n", 1)
            else:
                self._print("└" + ("───┴" * (ncols-1)) + "───┘\n", 1)

    def print_player_pieces(self) -> None:
        """
        Prints each player's piece summary to the screen

        Inputs:
            blokus: The blokus game

        Returns: None, prints piece summary
        """
        blokus = self.blokus
        for player in range(1, blokus.num_players + 1):
            for kind in ShapeKind:
                if kind in blokus.remaining_shapes(player):
                    self._print(kind.value + " ", player + 1)
                else:
                    self._print(kind.value + " ", 4)
            self._print("\n", 1)

    def print_current_player(self) -> None:
        """
        Prints the current player

        Inputs:
            blokus: The blokus game

        Returns: None, prints current player
        """
        blokus = self.blokus
        self._print(f"Current Player : {blokus.curr_player}", 1)

    def get_pending_piece(self) -> tuple[ShapeKind, Piece, Shape]:
        """
        Selects and returns the pending piece for the current player

        Inputs:
            blokus: The blokus game
            player: A player in the blokus game

        Returns: [ShapeKind] The pending piece
        """
        blokus = self.blokus
        player = blokus.curr_player
        shape_kind = random.choice(blokus.remaining_shapes(player))
        shape = blokus.shapes[shape_kind]
        mid_point = blokus.size // 2
        piece = Piece(shape)
        piece.set_anchor((mid_point, mid_point))
        return (shape_kind, piece, shape)

    def move_piece(self, pending_shape, direction) -> None:
        squares = pending_shape.squares
        if direction == curses.KEY_LEFT:
            pending_shape.squares = [(x - 1, y) for (x, y) in squares]
        if direction == curses.KEY_RIGHT:
            pending_shape.squares = [(x + 1, y) for (x, y) in squares]
        if direction == curses.KEY_UP:
            pending_shape.squares = [(x, y + 1) for (x, y) in squares]
        if direction == curses.KEY_DOWN:
            pending_shape.squares = [(x, y - 1) for (x, y) in squares]

    def place_pending_piece(self) -> None:
        blokus = self.blokus
        pending_piece: ShapeKind = self.get_pending_piece(blokus)
        blokus.maybe_place(pending_piece)

    def _print(self, string: str, color: int): 
        self.screen.addstr(string, curses.color_pair(color))


if __name__ == '__main__':
    blokus: BlokusStub
    main()
        
        #print_board(blokus)
        #print_player_pieces(blokus)
        #print_current_player(blokus)
    