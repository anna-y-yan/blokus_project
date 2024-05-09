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
    curses.curs_set(0) #make cursor invisible

    # Color 0 is defined as WHITE on BLACK
    # player 1 will be color 1, player 2 color 2 ... etc.
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_BLUE, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_BLACK)

    tui = TUI(screen)
    pending_shapekind, pending_piece, player = tui.get_pending_piece()

    while True:
        tui.print_board(pending_piece)
        tui.print_player_pieces(pending_shapekind, player)
        tui.print_current_player()

        c = screen.getch()  # Get a single character
        if c == ESC:
            screen.addstr("\nThanks for playing! Press any key to exit.\n")
            screen.getch()
            break  # Exit the while loop

        elif c in ARROW_KEYS:
            pending_piece = tui.move_piece(pending_piece, c)
            screen.clear()

        elif c in ENTER_KEYS:
            if tui.place_pending_piece(pending_piece):
                #get pending piece of next player once one is placed down
                pending_shapekind, pending_piece, player = tui.get_pending_piece()
                screen.clear()
            else:
                #if the piece wasn't successfully placed, no change to board
                screen.clear()

class TUI:
    """
    Class for TUI of blokus game.
    """
    
    screen: Any

    def __init__(self, screen: Any):
        """
        Constructor for TUI class

        Inputs: screen[Any]

        Creates TUI object with screen attribute
        """
        if len(sys.argv) == 2:
            if sys.argv[1] == "duo":
                num_players = 2
                board_size = 14
                start_pos: set[Point] = {(4, 4), (9, 9)}
            elif sys.argv[1] == "mono":
                num_players = 1
                board_size = 11
                start_pos = {(5, 5)}
            else:
                num_players = 2
                board_size = int(sys.argv[1])
                start_pos = {(0, 0), (0, board_size - 1),
                                        (board_size - 1, 0),
                                        (board_size - 1, board_size - 1)}
            blokus = BlokusFake(num_players, board_size, start_pos)
            self.blokus = blokus
        else:
            self._print("Usage: python3 src/tui.py BOARD_SIZE", 4)

        self.screen = screen

    def print_board(self, pending_piece: Piece) -> None:
        """
        Prints the board to the screen

        Inputs:
            pending_piece [Piece]: the current pending piece

        Returns: None, prints board
        """
        blokus = self.blokus
        grid = blokus.grid
        board_start_pos = blokus.start_positions
        nrows = len(grid)
        ncols = len(grid[0])

        #Makes the top row
        self._print("┌" + ("───┬" * (ncols-1)) + "───┐\n", 0)

        for r in range(nrows):
            self._print("|", 0)
            for c in range(ncols):
                v = grid[r][c]
                #print start positions, current pending piece, empty squares
                if v is None:
                    if (r, c) in pending_piece.squares():
                        self._print(" ▒ ", 0)
                    elif (r, c) in board_start_pos:
                        self._print(" ● ", 0)
                    else:
                        self._print("   ", 0)

                #print played pieces
                else:
                    player, _ = v
                    if (r, c) in pending_piece.squares():
                        self._print(" ▒ ", 0)
                    elif player == 1:
                        self._print(" █ ", player)
                    elif player == 2:
                        self._print(" █ ", player)
                self._print("|", 0)
            self._print("\n", 0)
            if r < nrows - 1:
                self._print("├" + ("───┼" * (ncols-1)) + "───┤\n", 0)
            else:
                self._print("└" + ("───┴" * (ncols-1)) + "───┘\n", 0)

    def print_player_pieces(self, pending_shapekind: ShapeKind,
                            pending_player: int) -> None:
        """
        Prints each player's piece summary to the screen

        Inputs:
            pending_shapekind: the shapekind that is currently pending
            player: the player for which the piece is pending

        Returns: None, prints piece summary
        """
        blokus = self.blokus
        for player in range(1, blokus.num_players + 1):
            for kind in ShapeKind:
                #if remaining piece, will print in player's color
                if kind in blokus.remaining_shapes(player):
                    #pending piece for current player is in white
                    if kind == pending_shapekind and player == pending_player:
                        self._print(kind.value + " ", 0)
                    else:
                        self._print(kind.value + " ", player)
                #if already played, will print in black
                else:
                    self._print(kind.value + " ", 4)
            self._print("\n", 0)

    def print_current_player(self) -> None:
        """
        Prints the current player

        Inputs: None

        Returns: None, prints current player
        """
        blokus = self.blokus
        self._print("\nCurrent Player :", 0)
        self._print(f" {blokus.curr_player}", blokus.curr_player)

    def get_pending_piece(self) -> tuple[ShapeKind, Piece, int]:
        """
        Selects and returns the pending piece for the current player

        Inputs: None

        Returns:
            tuple[ShapeKind, Piece, int]: the pending piece's ShapeKind,
                                    the pending piece, and the current player
        """
        blokus = self.blokus
        player = blokus.curr_player
        shape_kind = random.choice(blokus.remaining_shapes(player))
        shape = blokus.shapes[shape_kind]
        mid_point = blokus.size // 2
        piece = Piece(shape)
        piece.set_anchor((mid_point, mid_point))
        return (shape_kind, piece, player)

    def move_piece(self, pending_piece: Piece, direction: Any) -> Piece:
        """
        Moves the pending piece around the board based on keyboard input 

        Inputs: 
            pending_piece [Piece]: the pending piece
            direction [Any]: a keyboard input from ARROW_KEYS
        
        Returns: [Piece] the moved pending piece
        """
        blokus = self.blokus
        assert pending_piece.anchor is not None
        (x, y) = pending_piece.anchor
        if direction == curses.KEY_LEFT:
            pending_piece.set_anchor((x, y - 1))
        if direction == curses.KEY_RIGHT:
            pending_piece.set_anchor((x, y + 1))
        if direction == curses.KEY_UP:
            pending_piece.set_anchor((x - 1, y))
        if direction == curses.KEY_DOWN:
            pending_piece.set_anchor((x + 1, y))

        if blokus.any_wall_collisions(pending_piece):
            self._print("Illegal move", 0)
            pending_piece.set_anchor((x,y))
            return pending_piece

        return pending_piece

    def place_pending_piece(self, pending_piece: Piece) -> bool:
        """
        Place the pending piece on the board

        Inputs:
            pending_piece[Piece]: the pending_piece
        
        Returns: True if piece was placed, False otherwise
        """
        blokus = self.blokus

        #if pending piece collides with another piece
        if not blokus.legal_to_place(pending_piece):
            return False
        blokus.maybe_place(pending_piece)
        return True

    def _print(self, string: str, color: int) -> None:
        """
        Prints strings to screen in given color

        Inputs:
            string [str]: the string to print
            color [int]: print color based on definitions from curses.init_pair
        
        Returns: None, adds string to screen using curses addstr()
        """
        self.screen.addstr(string, curses.color_pair(color))

if __name__ == '__main__':
    main()
