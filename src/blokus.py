"""
Blokus Class 
"""
from base import BlokusBase, Grid
from piece import Point
from typing import Optional
from shape_definitions import ShapeKind, definitions
from piece import Point, Shape, Piece
import copy

class Blokus(BlokusBase):
    """
    Blokus Class for Game Logic
    """
    _num_players: int
    _size: int
    _start_positions: set[Point]
    _grid: Grid
    _retired_players: set[int]
    _shapes: dict[ShapeKind, Shape]
    _game_over: bool
    _played_shapes: dict[int, set[ShapeKind]]
    _played_pieces: dict[int, set[Piece]]
    _curr_player: int

    def __init__(self, num_players: int, 
                 size: int, start_positions: set[tuple[int, int]]) -> None:
        """
        Blokus Class Constructor

        Inputs:
            num_players [int]: number of players participated in the game
            size [int]: the size of the board (n times n)
            start_positions [set[tuple[int, int]]]: the starting position of
            each player
        """
        super().__init__(num_players, size, start_positions)
        self._grid = [[None] * size for _ in range(size)]
        self._retired_players = set()
        self._shapes = {}
        self._start_positions = start_positions
        self._game_over = False
        self._played_shapes = {player: set() for player in range(1, num_players+1)}
        self._played_pieces = {player: set() for player in range(1, num_players+1)}
        self._curr_player = 1
        self._num_players = num_players

        if num_players < 1 or num_players > 4:
            raise ValueError("Invalid number of players")
        if size < 5:
            raise ValueError("Invalid board size")
        if any(x >= size or y>=size or x<0 or y<0 for x, y in start_positions):
            raise ValueError("Start positions out of bounds")
        if len(start_positions) < num_players:
            raise ValueError("Less start positions than actual players")
    
    @property
    def shapes(self) -> dict[ShapeKind, Shape]:
        """
        Returns all 21 Blokus shapes, as named and defined by
        the string representations in shape_definitions.py.

        The squares and origin, if any, of each shape should
        correspond to the locations and orientations defined
        in shape_definitions. For example, the five-square
        straight piece is called ShapeKind.FIVE, defined as a
        vertical line (as opposed to horizontal), and has its
        origin at the middle (third) square.

        See shape_definitions.py for more details.
        """
        for kind, str in definitions.items():
            self._shapes[kind] = Shape.from_string(kind, str)
        return self._shapes


    @property
    def size(self) -> int:
        """
        Returns the board size (the number of squares per side).
        """
        return self._size

    @property
    def start_positions(self) -> set[Point]:
        """
        Returns the start positions.
        """
        return self._start_positions

    @property
    def num_players(self) -> int:
        """
        Returns the number of players. Players are numbered
        consecutively, starting from 1.
        """
        return self._num_players

    @property
    def curr_player(self) -> int:
        """
        Returns the player number for the player who must make
        the next move (i.e., "Whose turn is it?"). While the
        game is ongoing, this property never refers to a player
        that has played all of their pieces or that retired
        before playing all of their pieces. If the game is over,
        this property will not return a meaningful value.
        """
        return self._curr_player

    @property
    def retired_players(self) -> set[int]:
        """
        Returns the set of players who have retired. These
        players do not get any more turns; they are skipped
        over during subsequent gameplay.
        """
        return self._retired_players

    @property
    def grid(self) -> Grid:
        """
        Returns the current state of the board (i.e. Grid).
        There are two values tracked for each square (i.e. Cell)
        in the grid: the player number (an int) who has played
        a piece that occupies this square; and the shape kind
        of that piece. If no played piece occupies this square,
        then the Cell is None.
        """
        return self._grid

    @property
    def game_over(self) -> bool:
        """
        Returns whether or not the game is over. A game is over
        when every player is either retired or has played all
        their pieces.
        """
        #if all players have retired
        all_retired = (len(self._retired_players) == self._num_players)
        if all_retired:
            self._game_over = True
            return self._game_over

        #if all players have no remaining shapes
        players_with_none = 0
        for player in range(1, self.num_players + 1):
            if len(self.remaining_shapes(player)) == 0:
                players_with_none += 1
        if players_with_none == self.num_players:
            self._game_over = True
            return self._game_over

        #if only players with remaining shapes have retired
        active_players_with_pieces = any(
        len(self.remaining_shapes(player)) > 0 
        for player in range(1, self.num_players + 1)
        if player not in self._retired_players)

        if not active_players_with_pieces:
            self._game_over = True
            return self._game_over

        return self._game_over


    @property
    def winners(self) -> Optional[list[int]]:
        """
        Returns the (one or more) players who have the highest
        score. Returns None if the game is not over.
        """
        if not self.game_over:
            return None
        
        active_or_effective_players = {
            player: self.get_score(player) 
            for player in range(1, self._num_players + 1)
            if player not in self._retired_players or self._played_shapes[player]
        }
        
        if not active_or_effective_players:
            return list(self._retired_players) 
        
        max_score = max(active_or_effective_players.values())
        return [player for player,
            score in active_or_effective_players.items() if score == max_score]

    #
    # METHODS
    #

    def remaining_shapes(self, player: int) -> list[ShapeKind]:
        """
        Returns a list of shape kinds that a particular
        player has not yet played.
        """
        played = self._played_shapes[player]
        return [kind for kind in self.shapes.keys() if kind not in played]
    
    def played_shapes(self, player: int) -> list[ShapeKind]:
        """
        Compute the remaining shapes that aren't played

        Inputs:
            player: the player to check
        
        Return [list[ShapeKind]]: the list of shapes that are not played.
        """
        return list(self._played_shapes[player])


    def any_wall_collisions(self, piece: Piece) -> bool:
        """
        Check if the piece is outside of the board.

        Inputs:
            piece [Piece]: the piece to be played
        
        Returns [bool]: True if the piece collides with the wall,
        False otherwise.

        Raises ValueError if the player has already
        played a piece with this shape.

        Raises ValueError if the anchor of the piece
        is None.
        """
        if piece.anchor is None:
            raise ValueError("The anchor of the piece is None")
        if piece.shape.kind not in self.remaining_shapes(self._curr_player):
            raise ValueError(
                f"The piece is played already by player {self._curr_player}")

        x, y = piece.anchor
        for (r, c) in piece.shape.squares:
            board_r = r + x
            board_c = c + y
            if not (0 <= board_r < self.size and 0 <= board_c < self.size):
                return True
        return False


    def any_collisions(self, piece: Piece) -> bool:
        """
        Check if the piece to be played is alread played or outside of the board

        Inputs:
            piece [Piece]: the piece to be played
        
        Returns [bool]: True if a collision as described above occurs,
        False otherwise.
        
        Raises ValueError if the player has already
        played a piece with this shape.

        Raises ValueError if the anchor of the piece
        is None.
        """
        if self.any_wall_collisions(piece):
            return True
        assert(piece.anchor is not None)
        x, y = piece.anchor
        for (r, c) in piece.shape.squares:
            board_r = r + x
            board_c = c + y
            if self._grid[board_r][board_c] is not None:
                return True
        return False

    def cover_start_positions(self, piece: Piece) -> bool:
        """
        Determine whether the piece covers one of the start positions.
        """
        if piece.anchor is not None:
            anchor_x, anchor_y = piece.anchor
        for dx, dy in piece.shape.squares:
            grid_x = anchor_x + dx
            grid_y = anchor_y + dy
            if (grid_x, grid_y) in self.start_positions:
                return True
        return False  
    
    def is_there_edge(self, last_piece: Piece, curr_piece: Piece) -> bool:
        """
        True if the piece to be played shares no
        edges with the player's previously played pieces.
        """
        cardinal_neighbors = last_piece.cardinal_neighbors()
        for (x, y) in cardinal_neighbors:
            if (x, y) in curr_piece.squares():
                return False
        return True

    def share_corners(self, last_piece: Piece, curr_piece: Piece) -> bool:
        """
        True if the piece to be played shares one or more corners
        with the player's previously played pieces 
        """
        intercard_neighbors = last_piece.intercardinal_neighbors()
        for (x, y) in intercard_neighbors:
            if (x, y) in curr_piece.squares():
                return True
        return False


    def legal_to_place(self, piece: Piece) -> bool:
        """
        If the current player has not already played
        this shape, this method returns a boolean
        indicating whether or not the given piece is
        legal to place. This requires that:

         - if the player has not yet played any pieces,
           this piece would cover a start position;
         - the piece would not collide with a wall or any
           previously played pieces; and
         - the piece shares one or more corners but no edges
           with the player's previously played pieces.

        Raises ValueError if the player has already
        played a piece with this shape.

        Raises ValueError if the anchor of the piece
        is None.
        """
        if piece.shape.kind not in self.remaining_shapes(self._curr_player):
            raise ValueError("Shape has already been played or is not allowed.")
        if piece.anchor is None:
            raise ValueError("The anchor of the piece has not been set.")       
        
        if len(self.remaining_shapes(self.curr_player)) == 21:
            if not self.cover_start_positions(piece):
                return False
            else:
                return True
        
        if self.any_wall_collisions(piece) or self.any_collisions(piece):
            return False 
        
        share_corner = False
        no_edge_share = True
        for played_piece in self._played_pieces[self._curr_player]:
            if self.share_corners(played_piece, piece):
                    share_corner = True
            if not self.is_there_edge(played_piece, piece):
                    no_edge_share = False

        return share_corner and no_edge_share


    def maybe_place(self, piece: Piece) -> bool:
        """
        If the piece is legal to place, this method
        places the piece on the board, updates the
        current player and other relevant game state,
        and returns True.

        If not, this method leaves the board and current
        game state unmodified, and returns False.

        Note that the game does not necessarily end right
        away when a player places their last piece; players
        who have not retired and have remaining pieces
        should still get their turns.

        Raises ValueError if the player has already
        played a piece with this shape.

        Raises ValueError if the anchor of the piece
        is None.
        """
        if piece.shape.kind in self._played_shapes[self._curr_player]:
            raise ValueError("This shape has already been played by this player.")
        if piece.anchor is None:
            raise ValueError("Piece has no anchor")
        assert(piece.anchor is not None)
        if self.legal_to_place(piece):
            anchor_x, anchor_y = piece.anchor
            for dx, dy in piece.shape.squares:
                grid_x = anchor_x + dx
                grid_y = anchor_y + dy
                self._grid[grid_x][grid_y] = (self._curr_player, piece.shape.kind)
                if (grid_x, grid_y) in self.start_positions:
                    self.start_positions.discard((grid_x, grid_y))

            self._played_shapes[self._curr_player].add(piece.shape.kind)
            self._played_pieces[self._curr_player].add(piece)

            self.advance_to_next_player()
            return True
        return False

    def advance_to_next_player(self) -> None:
        """Move to the next eligible player."""
        starting_player = self._curr_player
        self._curr_player = (self._curr_player % self._num_players) + 1
        while self._curr_player in self.retired_players:
            if self._curr_player == starting_player:
                self._game_over = True
                break
            self._curr_player = (self._curr_player % self._num_players) + 1

    def retire(self) -> None:
        """
        The current player, who has not played all their pieces,
        may choose to retire. This player does not get any more
        turns; they are skipped over during subsequent gameplay.
        """
        self.retired_players.add(self.curr_player)
        all_retired = len(self.retired_players) == self._num_players
        if all_retired:
            self._game_over = True
        else:
            self.advance_to_next_player()


    def get_score(self, player: int) -> int:
        """
        Returns the score for a given player. A player's score
        can be computed at any time during gameplay or at the
        completion of a game.
        """
        pieces_placed = self._played_shapes[player]
        all_possible_pieces = set(self.shapes.keys())
        pieces_not_placed = all_possible_pieces - pieces_placed

        score = -sum(len(self.shapes[kind].squares) for kind in pieces_not_placed)

        if len(self.remaining_shapes(player)) == 0:
            if len(self.played_shapes(player)) != 0 and self.played_shapes(player)[-1] == ShapeKind.ONE:
                score += 20
            else:
                score += 15
        
        return score


    def available_moves(self) -> set[Piece]:
        """
        Returns the set of all possible moves that the current
        player may make. As with the arguments to the maybe_place
        method, a move is determined by a Piece, namely, one of
        the 21 Shapes plus a location and orientation.

        Notice there may be many different Pieces corresponding
        to a single Shape that are considered available moves
        (because they may differ in location and orientation).
        """
        current_player = self._curr_player
        valid_moves = set()

        remaining_shapes = self.remaining_shapes(self.curr_player)

        for shape_kind in remaining_shapes:
            shape = self.shapes[shape_kind]

            for flip in range(2): 
                for rotation in range(4):  
                    for row in range(self.size):
                        for col in range(self.size):
                            temp_piece = Piece(shape)  
                            temp_piece.set_anchor((row, col))

                            if flip == 1:
                                temp_piece.flip_horizontally()

                            for _ in range(rotation):
                                temp_piece.rotate_left()

                            if self.legal_to_place(temp_piece):
                                valid_moves.add(temp_piece)
        return valid_moves




            
