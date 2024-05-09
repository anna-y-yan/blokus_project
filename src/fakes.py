"""
Fake implementations of BlokusBase.

We provide a BlokusStub implementation, and
you must provide a BlokusFake implementation.
"""
from shape_definitions import ShapeKind
from piece import Point, Shape, Piece
from base import BlokusBase, Grid


class BlokusStub(BlokusBase):
    """
    Stub implementation of BlokusBase.

    This stub implementation behaves according to the following rules:

    - It only supports two players.
    - Only three of the 21 Blokus shapes are available:
      the one-square, two-square, and three-square straight pieces.
    - Players are allowed to place pieces in any position of the board
      they want, even if the piece collides with any squares of
      previously played pieces (squares of the new piece replace any
      conflicting ones).
    - Board positions are not validated. If a method is called with
      a position outside the board, it will likely cause an exception.
    - There is no consideration of start positions for a player's
      first move.
    - The constructor simulates two initial moves: placing
      Player 1's "1" piece in the top-left corner and
      Player 2's "2" piece in the bottom-right corner.
    - The game ends after six moves. The player, if any, who has a
      piece occupying the top-right corner of the board wins.
      Otherwise, the players tie.
    - The `remaining_shapes` method always says all three shapes remain.
    - The only shape that is considered available by `available_moves`
      is the one-square shape, and it is considered available everywhere
      on the board regardless of whether the corresponding positions are
      available or occupied.
    - Several methods return simple, unhelpful results (as opposed to
      raising NotImplementedErrors).
    """

    _shapes: dict[ShapeKind, Shape]
    _size: int
    _num_players: int
    _curr_player: int
    _grid: Grid
    _num_moves: int

    def __init__(
        self,
        num_players: int,
        size: int,
        start_positions: set[Point],
    ) -> None:
        """
        Constructor (See BlokusBase)

        This stub initializes a counter for number of moves
        in order to implement a simple game_over condition.

        Once everything is initialized, this stub implementation
        "simulates" two moves.
        """
        super().__init__(num_players, size, start_positions)
        self._shapes = self._load_shapes()
        self._size = size
        self._num_players = 2
        self._curr_player = 1
        self._grid = [[None] * size for _ in range(size)]
        self._num_moves = 0
        self._simulate_two_moves()
        
    def _load_shapes(self) -> dict[ShapeKind, Shape]:
        """
        Rather than reading in the representations of shapes
        from shape_definitions.py, this method manually builds
        three of the 21 kinds of shapes.

        See shape_definitions.py for more details.
        """
        # See shape_definitions.definitions[ShapeKind.ONE]
        shape_1 = Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)])

        # See shape_definitions.definitions[ShapeKind.TWO]
        shape_2 = Shape(ShapeKind.TWO, (0, 0), True, [(0, 0), (0, 1)])

        # See shape_definitions.definitions[ShapeKind.THREE]
        shape_3 = Shape(
            ShapeKind.THREE, (0, 1), True, [(0, -1), (0, 0), (0, 1)]
        )

        return {
            ShapeKind.ONE: shape_1,
            ShapeKind.TWO: shape_2,
            ShapeKind.THREE: shape_3,
        }

    def _simulate_two_moves(self) -> None:
        """
        Simulates two moves:

        - Player 1 places their ShapeKind.ONE piece in the top-left corner.
        - Player 2 places their ShapeKind.TWO piece in the bottom-right corner.

        This drives the game into a state where four more pieces
        can be played before entering the game_over condition
        (six moves total).
        """
        piece_1 = Piece(self.shapes[ShapeKind.ONE])
        piece_1.set_anchor((0, 0))
        self.maybe_place(piece_1)

        # This anchor position accounts for the origin of
        # ShapeKind.TWO as specified in shape_definitions.py.
        piece_2 = Piece(self.shapes[ShapeKind.TWO])
        piece_2.set_anchor((self.size - 1, self.size - 2))
        self.maybe_place(piece_2)

    @property
    def shapes(self) -> dict[ShapeKind, Shape]:
        """
        See BlokusBase
        """
        return self._shapes

    @property
    def size(self) -> int:
        """
        See BlokusBase
        """
        return self._size

    @property
    def start_positions(self) -> set[Point]:
        """
        See BlokusBase
        """
        return set()

    @property
    def num_players(self) -> int:
        """
        See BlokusBase
        """
        return self._num_players

    @property
    def curr_player(self) -> int:
        """
        See BlokusBase
        """
        return self._curr_player

    @property
    def retired_players(self) -> set[int]:
        """
        See BlokusBase
        """
        return set()

    @property
    def grid(self) -> Grid:
        """
        See BlokusBase
        """
        return self._grid

    @property
    def game_over(self) -> bool:
        """
        See BlokusBase
        """
        return self._num_moves == 6

    @property
    def winners(self) -> list[int]:
        """
        See BlokusBase
        """
        top_right_cell = self.grid[0][self.size - 1]
        if top_right_cell is None:
            return [1, 2]
        else:
            winner = top_right_cell[0]
            return [winner]

    def remaining_shapes(self, player: int) -> list[ShapeKind]:
        """
        See BlokusBase
        """
        return [ShapeKind.ONE, ShapeKind.TWO, ShapeKind.THREE]

    def any_wall_collisions(self, piece: Piece) -> bool:
        """
        See BlokusBase
        """
        return False

    def any_collisions(self, piece: Piece) -> bool:
        """
        See BlokusBase
        """
        return False

    def legal_to_place(self, piece: Piece) -> bool:
        """
        See BlokusBase
        """
        return True

    def maybe_place(self, piece: Piece) -> bool:
        """
        See BlokusBase
        """
        for r, c in piece.squares():
            self._grid[r][c] = (self.curr_player, piece.shape.kind)
        self._curr_player = (self.curr_player % self.num_players) + 1
        self._num_moves += 1
        return True

    def retire(self) -> None:
        """
        See BlokusBase
        """
        pass

    def get_score(self, player: int) -> int:
        """
        See BlokusBase
        """
        return -999

    def available_moves(self) -> set[Piece]:
        """
        See BlokusBase
        """
        pieces = set()
        for r in range(self.size):
            for c in range(self.size):
                piece = Piece(self.shapes[ShapeKind.ONE])
                piece.set_anchor((r, c))
                pieces.add(piece)

        return pieces


#
# Your BlokusFake implementation goes here
from shape_definitions import definitions, ShapeKind
class BlokusFake(BlokusBase):
    """
    Stub implementation of BlokusBase.

    This stub implementation behaves according to the following rules:

    - It only supports two players.
    - Only three of the 21 Blokus shapes are available:
      the one-square, two-square, and three-square straight pieces.
    - Players are allowed to place pieces in any position of the board
      they want, even if the piece collides with any squares of
      previously played pieces (squares of the new piece replace any
      conflicting ones).
    - Board positions are not validated. If a method is called with
      a position outside the board, it will likely cause an exception.
    - There is no consideration of start positions for a player's
      first move.
    - The constructor simulates two initial moves: placing
      Player 1's "1" piece in the top-left corner and
      Player 2's "2" piece in the bottom-right corner.
    - The game ends after six moves. The player, if any, who has a
      piece occupying the top-right corner of the board wins.
      Otherwise, the players tie.
    - The `remaining_shapes` method always says all three shapes remain.
    - The only shape that is considered available by `available_moves`
      is the one-square shape, and it is considered available everywhere
      on the board regardless of whether the corresponding positions are
      available or occupied.
    - Several methods return simple, unhelpful results (as opposed to
      raising NotImplementedErrors).
    """

    _shapes: dict[ShapeKind, Shape]
    _size: int
    _num_players: int
    _curr_player: int
    _grid: Grid
    _retired_players: set[int]
    _num_moves: int
    _played_shapes: dict[int, set[ShapeKind]]
    # Imports and dependencies


# Assume BlokusBase is properly imported or defined elsewhere
# from base import BlokusBase
    """Extended BlokusBase with specific rules and behaviors."""
    def __init__(self, num_players: int, size: int, start_positions: set[tuple[int, int]]):
        if num_players not in {1, 2}:
            raise ValueError("Number of players should be either 1 or 2.")
        super().__init__(num_players, size, start_positions)
        self._shapes = {}
        self._size = size
        self._grid = [[None for _ in range(size)] for _ in range(size)]
        self._current_player = 1
        self._retired_players = set()
        self._game_over = False
        self._played_shapes = {player: set() for player in range(1, num_players+1)}
        
        #added attribute to keep track of remaining_shapes of players
        self.all_remaining = {}
        for i in range(self.num_players):
            self.all_remaining[i + 1] = list(definitions.keys())


    @property
    def shapes(self) -> dict[ShapeKind, Shape]:
        """
        Returns a dictionary of shape kinds to Shape objects as defined in the game.
        See BlokusBase for more details.
        """
        shapes: dict[ShapeKind, Shape] = {
        ShapeKind.ONE: Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)]),
        ShapeKind.TWO: Shape(ShapeKind.TWO, (0, 0), True, [(0, 0), (0, 1)]),
        ShapeKind.THREE: Shape(ShapeKind.THREE, (0, 1), True, [(0, -1), 
    (0, 0), (0, 1)]),
        ShapeKind.C: Shape(ShapeKind.C, (0, 0), True, [(0, 0), (0, 1), (1, 0)]),
        ShapeKind.FOUR: Shape(ShapeKind.FOUR, (0, 1), True, [(0, -1), 
    (0, 0), (0, 1), (0, 2)]),
        ShapeKind.SEVEN: Shape(ShapeKind.SEVEN, (1, 1), True, [(-1, -1), (-1, 0),
    (0, 0), (1, 0)]),
        ShapeKind.S: Shape(ShapeKind.S, (0, 1), True, [(0, 0), (0, 1), (1, -1),
    (1, 0)]),
        ShapeKind.LETTER_O: Shape(ShapeKind.LETTER_O, (0, 0), False, [(0, 0), 
    (0, 1), (1, 0), (1, 1)]),
        ShapeKind.A: Shape(ShapeKind.A, (1, 1), True, [(-1, 0), 
    (0, -1), (0, 0), (0, 1)]),
        ShapeKind.F: Shape(ShapeKind.F, (1, 1), True, [(-1, 0), (-1, 1), 
    (0, -1), (0, 0), (1, 0)]),
        ShapeKind.FIVE: Shape(ShapeKind.FIVE, (2, 0), True, [(-2, 0), 
    (-1, 0), (0, 0), (1, 0), (2, 0)]),
        ShapeKind.L: Shape(ShapeKind.L, (0, 2), True, [(-2, 0), (-1, 0),
    (0, 0), (1, 0), (1, 1)]),
        ShapeKind.N: Shape(ShapeKind.N, (1, 0), True, [(-1, 1), (0, 0),
    (0, 1), (1, 0), (2, 0)]),
        ShapeKind.P: Shape(ShapeKind.P, (1, 1), True, [(-1, -1), 
    (-1, 0), (0, -1), (0, 0), (1, -1)]),
        ShapeKind.T: Shape(ShapeKind.T, (1, 1), True, [(-1, -1), (-1, 0),
    (-1, 1), (0, 0), (1, 0)]),
        ShapeKind.U: Shape(ShapeKind.U, (1, 1), True, [(-1, -1), (-1, 1),
    (0, -1), (0, 0), (0, 1)]),
        ShapeKind.V: Shape(ShapeKind.V, (1, 1), True, [(-1, 1), 
    (0, 1), (1, -1), (1, 0), (1, 1)]),
        ShapeKind.W: Shape(ShapeKind.W, (1, 1), True, [(-1, 1), (0, 0), (0, 1),
    (1, -1), (1, 0)]),
        ShapeKind.X: Shape(ShapeKind.X, (1, 1), True, [(-1, 0), (0, -1),
    (0, 0), (0, 1), (1, 0)]),
        ShapeKind.Y: Shape(ShapeKind.Y, (1, 1), True, [(-1, 0), (0, -1), 
    (0, 0), (1, 0), (2, 0)]),
        ShapeKind.Z: Shape(ShapeKind.Z, (1, 1), True, [(-1, -1), 
    (-1, 0), (0, 0), (1, 0), (1, 1)]),
    }
        return shapes

    @property
    def size(self) -> int:
        """
        Returns the size of the game board, i.e., the number of squares on each side.
        See BlokusBase for more details.
        """
        return self._size

    @property
    def start_positions(self) -> set[Point]:
        """
        Returns a set of starting positions on the board.
        See BlokusBase for more details.
        """
        return self._start_positions

    @property
    def num_players(self) -> int:
        """
        Returns the number of players in the game.
        See BlokusBase for more details.
        """
        return self._num_players

    @property
    def curr_player(self) -> int:
        """
        Returns the current player number.
        See BlokusBase for more details.
        """
        return self._current_player

    @property
    def retired_players(self) -> set[int]:
        """
        Returns a set of players who have retired from the game.
        See BlokusBase for more details.
        """
        return self._retired_players

    @property
    def grid(self) -> Grid:
        """
        Returns the current state of the game grid.
        See BlokusBase for more details.
        """
        return self._grid


    @property
    def game_over(self) -> bool:
        """Returns whether or not the game is over. A game is over
        when every player is either retired or has played all
        their pieces."""
        
        all_retired = all(player in self._retired_players for player
                          in range(1, self._num_players + 1))
        no_pieces_left = all(len(self._played_shapes[player]) ==
                             len(self.shapes)
                             for player in range(1, self._num_players + 1)
                             if player not in self._retired_players)

        game_over_condition = all_retired or no_pieces_left
        if not game_over_condition:
            print(f"Not all players have retired: {self._retired_players}")
            for player in range(1, self._num_players + 1):
                if player not in self._retired_players:
                    print(f"Player {player} pieces left: {set(self.shapes.keys()) - self._played_shapes[player]}")
        return game_over_condition


    @property
    def winners(self) -> list[int]:
        """Determine winners based on their 
        active participation and retirement status."""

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

    def remaining_shapes(self, player: int) -> list[ShapeKind]:
        """
        Compute the remaining shapes that aren't played

        Inputs:
            player: the player to check
        
        Return [list[ShapeKind]]: the list of shapes that are not played.
        """
        return self.all_remaining[player]
    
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
        """
        if piece.anchor is None:
            raise ValueError("The anchor of the piece is None")
        if piece.shape.kind not in self.remaining_shapes(self._current_player):
            raise ValueError(f"The piece is played already by player {self._current_player}")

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

    def legal_to_place(self, piece: Piece) -> bool:
        """Determine if the piece can be played on the board

        Inputs:
            piece [Piece]: the piece to be played
        
        Returns [bool]: True if the piece can be placed, False otherwise.
        """
        if piece.shape.kind not in self.remaining_shapes(self._current_player):
            raise ValueError("Shape has already been played or is not allowed.")
        return not self.any_wall_collisions(piece) and not self.any_collisions(piece)

    def maybe_place(self, piece: Piece) -> bool:
        """
        Place the piece on the board if it fits legal_to_place

        Inputs:
            piece [Piece]: the piece to be played
        
        Return True if the piece is placed on the board, False otherwise.
        """
        if piece.shape.kind in self._played_shapes[self._current_player]:
            raise ValueError("This shape has already been played by this player.")
        assert(piece.anchor is not None)
        if self.legal_to_place(piece):
            anchor_x, anchor_y = piece.anchor
            for dx, dy in piece.shape.squares:
                grid_x = anchor_x + dx
                grid_y = anchor_y + dy
                self._grid[grid_x][grid_y] = (self._current_player, piece.shape.kind)

            self._played_shapes[self._current_player].add(piece.shape.kind)
            self.all_remaining[self._current_player].remove(piece.shape.kind)
            self.advance_to_next_player()
            return True
        return False

    def advance_to_next_player(self) -> None:
        """Move to the next eligible player."""
        starting_player = self._current_player
        self._current_player = (self._current_player % self._num_players) + 1
        while self._current_player in self._retired_players:
            if self._current_player == starting_player:
                self._game_over = True
                break
            self._current_player = (self._current_player % self._num_players) + 1


    def retire(self) -> None:
        """Mark the current player as retired and advance to next player."""
        self._retired_players.add(self._current_player)
        all_retired = len(self._retired_players) == self._num_players
        if all_retired:
            self._game_over = True
        else:
            self.advance_to_next_player()


    def get_score(self, player: int) -> int:
        """
        Calculate the score for a given player based on the pieces they have not placed.
        This example uses the number of squares 
        each unplaced piece covers as the scoring metric.

        Inputs:
            player [int]: the player
        
        Returns [int]: the score of the player.
        """
        pieces_placed = self._played_shapes[player]
        all_possible_pieces = set(self.shapes.keys())
        pieces_not_placed = all_possible_pieces - pieces_placed

        score = -sum(len(self.shapes[kind].squares) for kind in pieces_not_placed)
        return score

    def available_moves(self) -> set[Piece]:
        current_player = self._current_player
        valid_moves = set()

        remaining_shapes = self.remaining_shapes(current_player)

        for shape_kind in remaining_shapes:
            shape = self.shapes[shape_kind]
            for row in range(self.size):
                for col in range(self.size):
                    temp_piece = Piece(shape)
                    temp_piece.set_anchor((row, col))
                    if self.legal_to_place(temp_piece):
                        valid_moves.add(temp_piece)
        return valid_moves
