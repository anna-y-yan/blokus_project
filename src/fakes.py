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
    _num_moves: int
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
        return set()  # Assuming starting positions are not to be modified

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
        """
        Determines whether the game is over based on the state of players and remaining shapes.
        Returns True if the game is over, otherwise False.
        See BlokusBase for more details.
        """
        if len(self.retired_players) == self.num_players:
            return True
        for player in range(1, self.num_players + 1):
            if len(self.remaining_shapes(player)) != 0:
                return False
        return True

    @property
    def winners(self) -> list[int]:
        """
        Determines the winners of the game based on scores.
        Returns a list of player numbers who have the highest scores.
        If the game is not over, returns None.
        See BlokusBase for more details.
        """
        if not self._game_over:
            return None
        scores = {player: self.get_score(player) for player in range(1, self.num_players + 1)}
        max_score = max(scores.values())
        return [player for player, score in scores.items() if score == max_score]
    
    def remaining_shapes(self, player: int) -> list[ShapeKind]:
        return self.all_remaining[player]
    
    def any_wall_collisions(self, piece: Piece) -> bool:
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
        if self.any_wall_collisions(piece):
            return True
        x, y = piece.anchor
        for (r, c) in piece.shape.squares:
            board_r = r + x
            board_c = c + y
            if self._grid[board_r][board_c] is not None:
                return True
        return False

    def legal_to_place(self, piece: Piece) -> bool:
        if piece.shape.kind not in self.remaining_shapes(self._current_player):
            raise ValueError("Shape has already been played or is not allowed.")
        return not self.any_wall_collisions(piece) and not self.any_collisions(piece)

    def maybe_place(self, piece: Piece) -> bool:
        #raise value error if piece not in remaining_pieces
        #if piece.shape.kind not in self.remaining_shapes(self._current_player):
            #raise ValueError
        if self.legal_to_place(piece):
            for r, c in piece.squares():
                self._grid[r][c] = (self._current_player, piece.shape.kind)
            self._current_player = (self._current_player % self.num_players) + 1
            #remove piece from remaining_pieces of current player
            #self.remaining_shapes(self._current_player).remove(piece.shape.kind)
            return True
        return False
    
    def retire(self) -> None:
        self._retired_players.add(self._current_player)

        next_player = (self._current_player % self._num_players) + 1
        while next_player in self._retired_players:
            next_player = (next_player % self._num_players) + 1
            if next_player == self._current_player:  
                self._game_over = True
                return

        self._current_player = next_player


    def get_score(self, player: int) -> int:
        remaining_shapes = self.remaining_shapes(player)
        score = -sum(len(self.shapes[shape].squares) for shape in remaining_shapes)
        return score

    def available_moves(self):
        raise NotImplementedError("Available moves functionality not implemented.")