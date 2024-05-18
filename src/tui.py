"""
TUI for Blokus
"""
import sys
from typing import Optional, Any
import random
import curses
import click

from colorama import Fore, Style

from fakes import BlokusStub, BlokusFake
from blokus import Blokus
from shape_definitions import ShapeKind
from piece import Piece, Shape

Point = tuple[int, int]

ESC = 27
SPACE = 32
ENTER_KEYS = [10, 13]
ARROW_KEYS = [curses.KEY_LEFT, curses.KEY_RIGHT, curses.KEY_UP, curses.KEY_DOWN]
curses.set_escdelay(25)

PIECES = ["1", "2", "3", "4", "5", "7", "A", "a", "C", "c", "F", "f", "S", "s",
          "L", "l", "N", "n", "O", "o", "P", "p", "T", "t", "U", "u", "V", "v",
          "W", "w", "X", "x", "Y", "y", "Z", "z"]

PIECE_KEYS = {i : ord(i) for i in PIECES}

FLIPS_ROT = [ord("r"), ord("e"), SPACE]

@click.command("banner")
@click.option("-n", "--num-players", default=2)
@click.option("-s", "--size", default=14)
@click.option("-p", "--start-position", nargs=2, multiple=True, default=[(4, 4), (9, 9)])
@click.option("--game", type=click.Choice(["mono", "duo", "classic-2", "classic-3", "classic-4"]))
def main(num_players, size, start_position, game) -> None:
    if game == "mono":
        num_players = 1
        size = 11
        start_positions = {(5, 5)}
    elif game == "duo":
        num_players = 2
        size = 14
        start_positions = {(4, 4), (9, 9)}
    elif game in ["classic-2", "classic-3", "classic-4"]:
        num_players = int(game[-1])
        size = 20
        start_positions = {(0, 0), (0, size - 1), (size - 1, 0),
                          (size - 1, size - 1)}
    else:
        start_positions = set()
        if isinstance(start_position, list):
            start_positions = {i for i in start_position}
        else:
            for point in start_position:
                start_positions.add(point)
    blokus = Blokus(num_players=num_players, size=size, start_positions=start_positions)
    
    curses.wrapper(_main, blokus)


def _main(screen: Any, blokus) -> None:

    curses.curs_set(0) #make cursor invisible

    # Color 0 is defined as WHITE on BLACK
    # player 1 will be color 1, player 2 color 2 ... etc.
    curses.init_pair(1, curses.COLOR_RED, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)
    curses.init_pair(5, curses.COLOR_BLACK, curses.COLOR_BLACK)
    
    tui = TUI(screen, blokus)
    
    pending_shapekind = None
    pending_piece = None
    player = 1

    while True:
        tui.print_board(pending_piece)
        tui.print_player_summary(pending_shapekind, player)
        tui.print_current_player()

        c = screen.getch()  # Get a single character
        if c == ESC:
            screen.addstr("\nThanks for playing! Press any key to exit.\n")
            screen.getch()
            break  # Exit the while loop

        if c in PIECE_KEYS.values():
            pending_shapekind, pending_piece, player = tui.get_pending_piece(c)
            screen.clear()

        elif c in FLIPS_ROT:
            pending_piece = tui.flip_rotate(pending_piece, c)
            screen.clear()

        elif c in ARROW_KEYS:
            if pending_piece == None:
                screen.clear()
            else:
                pending_piece = tui.move_piece(pending_piece, c)
                screen.clear()

        elif c in ENTER_KEYS:
            if pending_piece == None:
                screen.clear()
            elif tui.place_pending_piece(pending_piece):
                #clear pending piece for next player once this one is placed
                pending_shapekind = pending_piece = None
                screen.clear()
            else:
                #if the piece wasn't successfully placed, no change to board
                screen.clear()
        
        elif c == ord("q"):
            tui.retire()
            pending_piece = pending_shapekind = None
            screen.clear()

        else:
            screen.clear()

class TUI:
    """
    Class for TUI of blokus game.
    """
    
    screen: Any

    def __init__(self, screen: Any, blokus):
        """
        Constructor for TUI class

        Inputs: screen[Any]

        Creates TUI object with screen attribute
        """
        #if len(sys.argv) == 2:
            #if sys.argv[1] == "duo":
                #num_players = 2
                #board_size = 14
                #start_pos: set[Point] = {(4, 4), (9, 9)}
            #elif sys.argv[1] == "mono":
                #num_players = 1
                #board_size = 11
                #start_pos = {(5, 5)}
            #else:
                #num_players = 2
                #board_size = int(sys.argv[1])
                #start_pos = {(0, 0), (0, board_size - 1),
                                        #(board_size - 1, 0),
                                        #(board_size - 1, board_size - 1)}
            #blokus = Blokus(num_players, board_size, start_pos)

        self.blokus = blokus
        #else:
            #self._print("Usage: python3 src/tui.py BOARD_SIZE", 4)

        self.screen = screen

    def print_board(self, pending_piece: Optional[Piece]) -> None:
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
                    if pending_piece is not None and (r, c) in pending_piece.squares():
                        self._print(" ▒ ", 0)
                    elif (r, c) in board_start_pos:
                        self._print(" ● ", 0)
                    else:
                        self._print("   ", 0)

                #print played pieces
                else:
                    player, _ = v
                    if pending_piece is not None and (r, c) in pending_piece.squares():
                        self._print(" ▒ ", 0)
                    elif player in {1, 2, 3, 4}:
                        self._print(" █ ", player)
                    #elif player == 2:
                        #self._print(" █ ", player)
                self._print("|", 0)
            self._print("\n", 0)
            if r < nrows - 1:
                self._print("├" + ("───┼" * (ncols-1)) + "───┤\n", 0)
            else:
                self._print("└" + ("───┴" * (ncols-1)) + "───┘\n", 0)

    def print_player_summary(self, pending_shapekind: Optional[ShapeKind],
                            pending_player: int) -> None:
        """
        Prints each player's piece, retirement, and score summary to the screen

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
                    self._print(kind.value + " ", 5)
            
            self._print("      score: ", 0)
            self._print(str(blokus.get_score(player)), player)
            if player in blokus.retired_players:
                self._print("       RETIRED", 0)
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

        if blokus.game_over:
            self._print("\n\nGame over! The winner is: ", 0)
            for winner in blokus.winners:
                self._print(f"Player {winner} ", winner)

    def get_pending_piece(self, c) -> tuple[Optional[ShapeKind], Optional[Piece], int]:
        """
        Selects and returns the pending piece for the current player

        Inputs: 
            c [int]: the key pressed by player

        Returns:
            tuple[ShapeKind, Piece, int]: the pending piece's ShapeKind,
                                    the pending piece, and the current player
            None if the piece is not available for the current character or 
                if pending piece was just placed and no piece has been selected
        """
        piece_char = chr(c)
        blokus = self.blokus
        player = blokus.curr_player

        #if c in ENTER_KEYS:
            #return (None, None, player)
        
        for kind in ShapeKind:
            if piece_char.capitalize() == kind.value:
                #if the shape has already been played, pending piece is None
                if kind not in blokus.remaining_shapes(player):
                    return (None, None, player)
                shape_kind = kind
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

    def flip_rotate(self, pending_piece: Piece, c: int) -> Piece:
        """
        Returns: True if piece was flipped or rotated, False otherwise
        """
        blokus = self.blokus
        if pending_piece is None:
            return pending_piece
        if c == ord("r"):
            pending_piece.rotate_right()
            if blokus.any_wall_collisions(pending_piece):
                pending_piece.rotate_left()
        elif c == ord("e"):
            pending_piece.rotate_left()
            if blokus.any_wall_collisions(pending_piece):
                pending_piece.rotate_right()
        elif c == SPACE:
            pending_piece.flip_horizontally()
            if blokus.any_wall_collisions(pending_piece):
                pending_piece.flip_horizontally()
        return pending_piece

    def retire(self) -> None:
        blokus = self.blokus
        blokus.retire()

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
