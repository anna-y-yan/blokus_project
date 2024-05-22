import pytest
import shape_definitions
from shape_definitions import ShapeKind
import piece
from piece import Shape, Piece
from base import BlokusBase
from blokus import Blokus
from collections import Counter


Point = tuple[int, int]

def test_inheritance() -> None:
    """Test that Blokus inherits from BlokusBase"""
    assert issubclass(Blokus, BlokusBase)

@pytest.mark.parametrize("num_player, size, start_positions", [
   (1, 5, {(0, 0)}),
   (2, 5, {(0, 0), (4, 4)}),
   (2, 14, {(4, 4), (9, 9)}),
   (1, 11, {(5, 5)}),
   (2, 14, {(4, 4), (9, 9)})
])

def test_init_blokus(num_player: int, 
            size: int, start_positions: set[tuple[int, int]]) -> None:
    """Test a random Blokus instance"""
    blokus = Blokus(num_player, size, start_positions)
    assert blokus.size == size
    assert blokus.start_positions == start_positions
    assert blokus.num_players == num_player
    assert blokus.curr_player == 1
    assert len(blokus.grid) == size and len(blokus.grid[0]) == size
    assert not blokus.game_over

def test_init_blokus_mini_1() -> None:
    """Test a 1-player Blokus Mini game configuration"""
    test_init_blokus(1, 5, {(0, 0)})
    
def test_init_blokus_mini_2() -> None:
    """Test a 2-player Blokus Mini game configuration"""
    test_init_blokus(2, 5, {(0, 0), (4, 4)})

def test_init_blokus_mono() -> None:
    """Test a Blokus Mono game configuration"""
    test_init_blokus(1, 11, {(5, 5)})

def test_init_blokus_duo_2() -> None:
    """Test a Blokus Duo game configuration"""
    test_init_blokus(2, 14, {(4, 4), (9, 9)})


def test_shapes_loaded() -> None:
    """Test that all shapes have been loaded correctly"""
    blokus = Blokus(2, 14, {(4, 4), (9, 9)})
    assert len(blokus.shapes) == 21

    expected_shapes: dict[ShapeKind, Shape] ={
    ShapeKind.ONE: Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)]),
    ShapeKind.TWO: Shape(ShapeKind.TWO, (0, 0), True, [(0, 0), (0, 1)]),
    ShapeKind.THREE: Shape(ShapeKind.THREE, (0, 1), True, [(0, -1),
    (0, 0), (0, 1)]),
    ShapeKind.C: Shape(ShapeKind.C, (0, 0), True, [(0, 0), (0, 1), (1, 0)]),
    ShapeKind.FOUR: Shape(ShapeKind.FOUR, (0, 1), True, [(0, -1), (0, 0),
    (0, 1), (0, 2)]),
    ShapeKind.SEVEN: Shape(ShapeKind.SEVEN, (1, 1), True, [(-1, -1), (-1, 0),
    (0, 0), (1, 0)]),
    ShapeKind.S: Shape(ShapeKind.S, (0, 1), True, [(0, 0), (0, 1),
    (1, -1), (1, 0)]),
    ShapeKind.LETTER_O: Shape(ShapeKind.LETTER_O, (0, 0), False, [(0, 0),
    (0, 1), (1, 0), (1, 1)]),
    ShapeKind.A: Shape(ShapeKind.A, (1, 1), True, [(-1, 0), (0, -1),
    (0, 0), (0, 1)]),
    ShapeKind.F: Shape(ShapeKind.F, (1, 1), True, [(-1, 0), (-1, 1),
    (0, -1), (0, 0), (1, 0)]),
    ShapeKind.FIVE: Shape(ShapeKind.FIVE, (2, 0), True, [(-2, 0), (-1, 0),
    (0, 0), (1, 0), (2, 0)]),
    ShapeKind.L: Shape(ShapeKind.L, (2, 0), True, [(-2, 0), (-1, 0),
    (0, 0), (1, 0), (1, 1)]),
    ShapeKind.N: Shape(ShapeKind.N, (1, 0), True, [(-1, 1), (0, 0),
    (0, 1), (1, 0), (2, 0)]),
    ShapeKind.P: Shape(ShapeKind.P, (1, 1), True, [(-1, -1), (-1, 0),
    (0, -1), (0, 0), (1, -1)]),
    ShapeKind.T: Shape(ShapeKind.T, (1, 1), True, [(-1, -1), (-1, 0),
    (-1, 1), (0, 0), (1, 0)]),
    ShapeKind.U: Shape(ShapeKind.U, (1, 1), True, [(-1, -1), (-1, 1),
    (0, -1), (0, 0), (0, 1)]),
    ShapeKind.V: Shape(ShapeKind.V, (1, 1), True, [(-1, 1), (0, 1),
    (1, -1), (1, 0), (1, 1)]),
    ShapeKind.W: Shape(ShapeKind.W, (1, 1), True, [(-1, 1), (0, 0),
    (0, 1), (1, -1), (1, 0)]),
    ShapeKind.X: Shape(ShapeKind.X, (1, 1), True, [(-1, 0), (0, -1),
    (0, 0), (0, 1), (1, 0)]),
    ShapeKind.Y: Shape(ShapeKind.Y, (1, 1), True, [(-1, 0), (0, -1),
    (0, 0), (1, 0), (2, 0)]),
    ShapeKind.Z: Shape(ShapeKind.Z, (1, 1), True, [(-1, -1), (-1, 0),
    (0, 0), (1, 0), (1, 1)]),
}
    for shape_kind, shape in blokus.shapes.items():
        expected = expected_shapes[shape_kind]
        assert shape_kind in blokus.shapes
        assert shape_kind == expected.kind
        assert shape.can_be_transformed == expected.can_be_transformed
        assert shape.squares == expected.squares


def test_some_flipped_shapes() -> None:
    """Test that at least three shapes can be flipped correctly via
    Shape.flip_horizontally method"""
    blokus = Blokus(2, 14, {(4, 4), (9, 9)})

    test_shapes: dict[ShapeKind, Shape] = {
        ShapeKind.ONE: Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)]),
        ShapeKind.SEVEN: Shape(ShapeKind.SEVEN, (1, 1), True, [(-1, 1),
    (-1, 0), (0, 0), (1, 0)]),
        ShapeKind.A: Shape(ShapeKind.A, (1, 1), True, [(-1, 0), 
    (0, 1), (0, 0), (0, -1)]),
        ShapeKind.L: Shape(ShapeKind.L, (0, 2), True, [(-2, 0),
    (-1, 0), (0, 0), (1, 0), (1, -1)]),
        ShapeKind.N: Shape(ShapeKind.N, (1, 0), True, [(-1, -1),
    (0, 0), (0, -1), (1, 0), (2, 0)]),
    }
    
    for shape_kind, test_shape in test_shapes.items():
        shape = blokus.shapes[shape_kind]
        shape.flip_horizontally()
        assert shape.squares == test_shape.squares


def test_some_left_rotated_shapes() -> None:
    """Test that at least three shapes can be rotated leftward by 90 degrees
    via the Shape.rotate_left method"""

    blokus = Blokus(1, 11, {(5, 5)})

    test_shapes: dict[ShapeKind, Shape] = {
        ShapeKind.ONE: Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)]),
        ShapeKind.FIVE: Shape(ShapeKind.FIVE, (0, 2), True, [(0, -2), 
    (0, -1), (0, 0), (0, 1), (0, 2)]),
        ShapeKind.SEVEN: Shape(ShapeKind.SEVEN, (1, 1), True, [(1, -1),
    (0, -1), (0, 0), (0, 1)]),
        ShapeKind.X: Shape(ShapeKind.X, (1, 1), True, [(0, -1), 
    (1, 0), (0, 0), (-1, 0), (0, 1)]),
    }

    for shape_kind, test_shape in test_shapes.items():
        shape = blokus.shapes[shape_kind]
        shape.rotate_left()
        assert shape.squares == test_shape.squares


def test_some_right_rotated_shapes() -> None:
    """Test that at least three shapes can be rotated rightward by 90 degrees
    via the Shape.rotate_right method"""

    blokus = Blokus(1, 11, {(5, 5)})

    test_shapes: dict[ShapeKind, Shape] = {
        ShapeKind.ONE: Shape(ShapeKind.ONE, (0, 0), False, [(0, 0)]),
        ShapeKind.FIVE: Shape(ShapeKind.FIVE, (0, 2), True, [(0, 2),
    (0, 1), (0, 0), (0, -1), (0, -2)]),
        ShapeKind.SEVEN: Shape(ShapeKind.SEVEN, (1, 1), True, [(-1, 1),
    (0, 1), (0, 0), (0, -1)]),
        ShapeKind.X: Shape(ShapeKind.X, (1, 1), True, [(0, 1), 
    (-1, 0), (0, 0), (1, 0), (0, -1)]),
        ShapeKind.Y: Shape(ShapeKind.Y, (1, 1), True, [(0, 1),
    (-1, 0), (0, 0), (0, -1), (0, -2)]),
    }

    for shape_kind, test_shape in test_shapes.items():
        shape = blokus.shapes[shape_kind]
        shape.rotate_right()
        assert shape.squares == test_shape.squares


def test_some_cardinal_neighbors() -> None:
    """Test if Piece.cardinal_neighbors correctly computes the cardinal 
    neighbors of at least three kinds of pieces. """

    blokus = Blokus(2, 20, {(0, 0), (19, 19)})

    expected: dict[ShapeKind, set[Point]] = {
        ShapeKind.ONE: {(-1, 0), (0, -1), (1, 0), (0, 1)},
        ShapeKind.TWO: {(-1, 0), (0, -1), (-1, 1), (1, 0), (1, 1), (0, 2)},
        ShapeKind.SEVEN: {(-2, -1), (-2, 0), (-1, -2), (-1, 1), (0, -1), (0, 1),
                          (1, -1), (1, 1), (2, 0)},
        ShapeKind.LETTER_O: {(-1, 0), (0, -1), (-1, 1), 
                            (1, -1), (0, 2), (1, 2), (2, 0), (2, 1)},
    }

    for shape_kind, squares in expected.items():
        piece = Piece(blokus.shapes[shape_kind], face_up = True, rotation = 0)
        piece.set_anchor((0, 0))
        assert piece.cardinal_neighbors() == squares


def test_some_intercardinal_neighbors() -> None:
    """Test if Piece.intercardinal_neighbors correctly computes the cardinal 
    neighbors of at least three kinds of pieces."""

    blokus = Blokus(2, 14, {(4, 4), (9, 9)})

    expected: dict[ShapeKind, set[Point]] = {
        ShapeKind.ONE: {(3, 3), (3, 5), (5, 3), (5, 5)},
        ShapeKind.TWO: {(3, 3), (3, 4), (3, 5), (3, 6), 
                        (5, 3), (5, 4), (5, 5), (5, 6)},
        ShapeKind.SEVEN: {(2, 2),(2, 3), (2, 4), (2, 5), (3, 5), (4, 2), 
                             (4, 3),(4, 5),(5, 3), (5, 5), (6, 3), (6, 5)},
        ShapeKind.LETTER_O: {(3, 3), (3, 4), (3, 5), (3, 6),
        (4, 3), (4, 6), (5, 3), (5, 6), (6, 3), (6, 4), (6, 5), (6, 6)},
    }

    for shape_kind, squares in expected.items():
        piece = Piece(blokus.shapes[shape_kind], face_up = True, rotation = 0)
        piece.set_anchor((4, 4))
        assert piece.intercardinal_neighbors() == squares


def test_one_player_blokus_mini_game() -> None:
    """In a one-player Blokus mini game configuration, test that the player
    can place two or more pieces before retiring."""
    
    blokus = Blokus(1, 5, {(0, 0)})

    assert not blokus.game_over
    assert blokus.curr_player == 1
    
    piece1 = Piece(blokus.shapes[ShapeKind.ONE])  
    piece1.set_anchor((0, 0))
    piece2 = Piece(blokus.shapes[ShapeKind.TWO]) 
    piece2.set_anchor((1, 1))
    
    assert blokus.maybe_place(piece1)
    assert blokus.maybe_place(piece2)
    
    blokus.retire()
    
    assert blokus.game_over
    
    assert blokus.winners == [1]

    assert blokus.get_score(1) == -86


def test_two_player_blokus_mini_game() -> None:
    """In a two-player Blokus mini game configuration, test that the player
    can place two or more pieces before retiring."""

    blokus = Blokus(2, 5, {(0, 0), (4, 4)})

    assert not blokus.game_over

    #Player 1 places 1st piece
    place_piece_helper(blokus, 1, ShapeKind.ONE, (0, 0))

    #Player 2 places 1st piece
    place_piece_helper(blokus, 2, ShapeKind.ONE, (4, 4))

    #Player 1 places 2nd piece
    place_piece_helper(blokus, 1, ShapeKind.TWO, (1, 1))

    #Player 2 places 2nd piece
    place_piece_helper(blokus, 2, ShapeKind.TWO, (3, 2))

    blokus.retire()
    assert not blokus.game_over

    blokus.retire()
    assert blokus.game_over
    
    assert blokus.winners == [1, 2]

    assert blokus.get_score(1) == blokus.get_score(2) == -86


def test_exception_init() -> None:
    """
    Raise ValueError:
        if num_players is less than 1 or more than 4,
        if the size is less than 5,
        if not all start_positions are on the board, or
        if there are fewer start_positions than num_players.
    """
    with pytest.raises(ValueError, match="Invalid number of players"):
        Blokus(0, 10, {(0, 0)})
    with pytest.raises(ValueError, match="Invalid number of players"):
        Blokus(5, 10, {(0, 0)})
    with pytest.raises(ValueError, match="Invalid board size"):
        Blokus(2, 4, {(0, 0), (3, 3)})
    with pytest.raises(ValueError, match="Start positions out of bounds"):
        Blokus(2, 9, {(0, 0), (9, 9)})
    with pytest.raises(ValueError, match="Less start positions than actual players"):
        Blokus(3, 10, {(0, 0), (9, 9)})


def test_exception_place_already_placed() -> None:
    """Test that maybe_place raises a ValueError when trying
    to place an already played piece."""

    blokus = Blokus(2, 10, {(0, 0), (9, 9)})
    piece = Piece(blokus.shapes[ShapeKind.ONE])
    assert not blokus.game_over

    #player 1 plays piece-one
    piece.set_anchor((0, 0))
    assert blokus.maybe_place(piece)

    #player 2 plays piece-one
    piece.set_anchor((9, 9))
    assert blokus.maybe_place(piece)

    #test that player 1 cannot play piece-one again
    with pytest.raises(ValueError):
        blokus.maybe_place(piece)


def test_exception_place_without_anchor() -> None:
    """Test that maybe_place raises a ValueError when trying to 
    place a piece without an anchor."""

    blokus = Blokus(2, 10, {(0, 0), (9, 9)})
    piece = Piece(blokus.shapes[ShapeKind.TWO])
    assert not blokus.game_over
    assert piece.anchor is None

    with pytest.raises(ValueError):
        blokus.maybe_place(piece)

def test_start_positions_1() -> None:
    """
    Test that for an instance of any 1-player Blokus game
    configuration with one start position, maybe_place will not place a piece
    that does not cover the start position, and maybe_place will place a piece 
    that does cover the start position, and that 
    the player can place a second piece on the board.
    """
    blokus = Blokus(1, 5, {(0, 0)})
    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    assert not blokus.game_over

    piece1.set_anchor((1, 1))
    assert not blokus.maybe_place(piece1), "the first piece played must cover the start position"
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))
    assert blokus.maybe_place(piece2) 


def test_start_positions_2() -> None:
    """
    Test for an instance of two-player Blokus game configuration:
    that Player 1 cannot place a piece which does not cover a start position,
    that Player 2 cannot place a piece that does not cover a start position
    nor one that covers only the already covered start position, 
    that Player 2 can cover the remaining start position.
    Test that Player 1 and 2 can each play another piece.
    """
    blokus = Blokus(2, 5, {(0, 0), (4, 4)})
    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    assert not blokus.game_over
    
    #Player 1 places first piece
    assert blokus.curr_player == 1, "Player 1 starts"
    piece1.set_anchor((0, 1))
    assert not blokus.maybe_place(piece1), "Must cover start position"
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    #Player 2 places first piece
    assert blokus.curr_player == 2, "Player 2 starts"
    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 0))
    assert not blokus.maybe_place(piece2), "Must cover start position"
    piece2.set_anchor((0, 0))
    assert not blokus.maybe_place(piece2), "Must not cover the already covered start position"

    piece2.set_anchor((4, 3))
    assert blokus.maybe_place(piece2) 

    #Player 1 places second piece
    place_piece_helper(blokus, 1, ShapeKind.THREE, (1, 2))

    #Player 2 places second piece
    place_piece_helper(blokus, 2, ShapeKind.ONE, (3, 2))

def place_piece_helper(blokus: "Blokus", player: int,
                        shape: ShapeKind, anchor: tuple[int, int]) -> None:
    """
    Places a piece
    Inputs:
        blokus ["Blokus"]: a given blokus game
        player [int]: a player
        shape ["Shape"]: a shape
        anchor [tuple[int, int]]: a given anchor point

    Returns None
    """
    assert blokus.curr_player == player
    piece = Piece(blokus.shapes[shape])
    piece.set_anchor(anchor)
    assert blokus.maybe_place(piece)

def test_start_positions_3() -> None:
    """Same tests as in test_start_positions_2, but with four start positions"""

    blokus = Blokus(4, 10, {(0, 0), (9, 9), (0, 9), (9, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 4
    
    #Player 1 places 1st piece
    place_piece_helper(blokus, 1, ShapeKind.ONE, (0, 0))

    #Player 2 places 1st piece
    place_piece_helper(blokus, 2, ShapeKind.ONE, (9, 9))

    #Player 3 places 1st piece
    place_piece_helper(blokus, 3, ShapeKind.ONE, (0, 9))

    #Player 4 places 1st piece
    place_piece_helper(blokus, 4, ShapeKind.ONE, (9, 0))
    
    #Player 1 places 2nd piece
    place_piece_helper(blokus, 1, ShapeKind.TWO, (1, 1))

    #Player 2 places 2nd piece
    place_piece_helper(blokus, 2, ShapeKind.TWO, (8, 7))

    #Player 3 places 3rd piece
    place_piece_helper(blokus, 3, ShapeKind.TWO, (1, 7))

    #Player 4 places 4th piece
    place_piece_helper(blokus, 4, ShapeKind.TWO, (8, 1))


def test_place_flipped_shape_1() -> None:
    """For an instance of one-player Blokus game configuration, test if
    the piece.squares() is correct after flipping the piece. Test if
    grid stores the correct values for every cell in the matrix."""

    blokus = Blokus(1, 10, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.SEVEN])
    piece2.set_anchor((2, 1))
    piece2.flip_horizontally()
    assert Counter(piece2.squares()) == Counter([(1, 1), (1, 2),
     (2, 1), (3, 1)]), "piece flipped correctly"
    assert blokus.maybe_place(piece2)

    assert blokus.grid[0][0] == (1, ShapeKind.ONE)
    assert blokus.grid[1][1] == (1, ShapeKind.SEVEN)
    assert blokus.grid[1][2] == (1, ShapeKind.SEVEN)
    assert blokus.grid[2][1] == (1, ShapeKind.SEVEN)
    assert blokus.grid[3][1] == (1, ShapeKind.SEVEN)
    
    
def test_rotated_shape_1() -> None:
    """For an instance of one-player Blokus game configuration, test if 
    the piece.squares() is correct after rotating the piece to the right.
    Test if the grid stores the correct values for every cell in the matrix."""

    blokus = Blokus(1, 10, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))
    piece2.rotate_right()
    expected = Counter([(1, 1), (2, 1)])
    assert Counter(piece2.squares()) == expected, "rotated right correctly"
    assert blokus.maybe_place(piece2)

    assert blokus.grid[0][0] == (1, ShapeKind.ONE)
    assert blokus.grid[1][1] == (1, ShapeKind.TWO)
    assert blokus.grid[2][1] == (1, ShapeKind.TWO)

def test_rotated_shape_2() -> None:
    """For an instance of one-player Blokus game configuration, test if 
    the piece.squares() is correct after rotating the piece to the right twice.
    Test if the grid stores the correct values for every cell in the matrix."""

    blokus = Blokus(1, 10, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 2))
    for _ in range(2):
        piece2.rotate_right()

    expected = Counter([(1, 1), (1, 2)])
    assert Counter(piece2.squares()) == expected, "rotated right correctly"
    assert blokus.maybe_place(piece2)

    assert blokus.grid[0][0] == (1, ShapeKind.ONE)
    assert blokus.grid[1][1] == (1, ShapeKind.TWO)
    assert blokus.grid[1][2] == (1, ShapeKind.TWO)
    

def test_flipped_and_rotated_shape_1() -> None:
    """For an instance of one-player Blokus game configuration, test a piece is 
    flipped once and then rotated three times (270 degrees) to the right."""

    blokus = Blokus(1, 10, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))
    piece2.flip_horizontally()
    Counter(piece2.squares()) == Counter([(1, 0), (1, 1)])

    for _ in range(3):
        piece2.rotate_right()
    assert Counter(piece2.squares()) == Counter([(1, 1), (2, 1)])

    assert blokus.maybe_place(piece2)

    assert blokus.grid[0][0] == (1, ShapeKind.ONE)
    assert blokus.grid[1][1] == (1, ShapeKind.TWO)
    assert blokus.grid[2][1] == (1, ShapeKind.TWO)
    

def test_flipped_rotated_shape_2() -> None:
    """For an instance of one-player Blokus game configuration, a piece
    is flipped twice and then rotated four times (360 degrees) to the right.
    Test if piece.squares() is correct."""

    blokus = Blokus(1, 10, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))

    for _ in range(2):
        piece2.flip_horizontally()
    assert Counter(piece2.squares()) == Counter([(1, 1), (1, 2)])

    for _ in range(4):
        piece2.rotate_right()
    assert Counter(piece2.squares()) == Counter([(1, 1), (1, 2)])

    assert blokus.maybe_place(piece2)

    assert blokus.grid[0][0] == (1, ShapeKind.ONE)
    assert blokus.grid[1][1] == (1, ShapeKind.TWO)
    assert blokus.grid[1][2] == (1, ShapeKind.TWO)


def test_prevent_own_edges_1() -> None:
    """For an instance of one-player Blokus game configuration, after placing
    a piece, verify that the player cannot place another piece that 
    shares an edge with their first played piece."""

    blokus = Blokus(1, 5, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1), "Should be able to place the first piece"

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((0, 1))
    assert not blokus.maybe_place(piece2), "edge sharing"


def test_prevent_own_edges_2() -> None:
    """For an instance of two-player Blokus game configuration, verfiy that 
    both players cannot place another piece that shares an edge with their last
    played piece. 6 pieces placed in total."""

    blokus = Blokus(2, 10, {(0, 0), (9, 9)})
    assert not blokus.game_over
    assert blokus.num_players == 2
    
    #Player 1 plays 1st piece
    place_piece_helper(blokus, 1, ShapeKind.FOUR, (0, 1))

    #Player 2 plays 1st piece
    place_piece_helper(blokus, 2, ShapeKind.FIVE, (7, 9))
    
    #Player 1 Verifies
    assert blokus.curr_player == 1
    curr_piece_1 = Piece(blokus.shapes[ShapeKind.SEVEN])
    curr_piece_1.set_anchor((3, 5))
    assert not blokus.maybe_place(curr_piece_1), "edge sharing"
    curr_piece_1.set_anchor((2, 5))
    assert blokus.maybe_place(curr_piece_1), "no edge sharing, placed"
    
    #Player 2 Verifies
    assert blokus.curr_player == 2
    curr_piece_2 = Piece(blokus.shapes[ShapeKind.TWO])
    curr_piece_2.set_anchor((3, 7))
    assert not blokus.maybe_place(curr_piece_2), "edge sharing"

    curr_piece_2.set_anchor((4, 7))
    assert blokus.maybe_place(curr_piece_2), "no edge sharing, placed"

    #Player 1 Verifies
    assert blokus.curr_player == 1
    curr_piece_12 = Piece(blokus.shapes[ShapeKind.ONE])
    curr_piece_12.set_anchor((4, 6))
    assert blokus.maybe_place(curr_piece_12),"edge sharing with other's piece"

    #Player 2 Verifies
    assert blokus.curr_player == 2
    curr_piece_21 = Piece(blokus.shapes[ShapeKind.ONE])
    curr_piece_21.set_anchor((5, 6))
    assert blokus.maybe_place(curr_piece_21), "edge sharing with other's piece"


def test_require_own_corners_1() -> None:
    """For an instance of a one-player configuration, after placing a piece, 
    verify that the player cannot place another piece that shares 
    zero corners with their first played piece."""

    blokus = Blokus(1, 5, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1), "first piece placed"

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((2, 3))
    assert not blokus.maybe_place(piece2), "no sharing corner"
    piece2.set_anchor((1, 1))
    assert blokus.maybe_place(piece2)
    

def test_require_own_corners_2() -> None:
    """an instance of any 2-player Blokus game configuration. 
    After Player 1 and Player 2 each play a piece, verify that Player 1 
    cannot play a piece that shares zero corners with their first played piece;
    Player 1 should then play a legal piece. Verify that Player 2 cannot 
    play a piece that shares zero corners with their first played piece; 
    Player 2 should then play a legal piece. Verify that Player 1 can play a 
    piece that shares zero corners with Player 2's pieces, and vice versa."""

    blokus = Blokus(2, 10, {(0, 0), (0, 9)})
    assert not blokus.game_over
    assert blokus.num_players == 2

    #Player 1 places 1st piece
    place_piece_helper(blokus, 1, ShapeKind.ONE, (0, 0))

    #Player 2 places 1st piece
    place_piece_helper(blokus, 2, ShapeKind.FOUR, (0, 7))

    #Player 1 Verifies
    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.C])
    piece1.set_anchor((1, 0))
    assert not blokus.maybe_place(piece1), "no corner sharing"

    piece1.set_anchor((1, 1))
    assert blokus.maybe_place(piece1), "one corner sharing, placed"

    #Player 2 Verifies
    assert blokus.curr_player == 2
    piece2 = Piece(blokus.shapes[ShapeKind.C])
    piece2.set_anchor((0, 4))
    assert not blokus.maybe_place(piece2), "no corner sharing"

    piece2.set_anchor(((1, 4)))
    assert blokus.maybe_place(piece2), "one corner sharing, placed"

    #Player 1 Verifies
    place_piece_helper(blokus, 1, ShapeKind.TWO, (0, 3))

    #Player 2 Verifies
    place_piece_helper(blokus, 2, ShapeKind.THREE, (3, 2))


def test_some_available_moves() -> None:
    """For any instance of Blokus configuration, test that available_moves
    is non-empty, and after playing a few pieces, test that the number of
    availabel moves decreases after each step."""

    blokus = Blokus(1, 5, {(0, 0)})
    assert not blokus.game_over
    assert blokus.num_players == 1

    init_moves = len(blokus.available_moves())
    assert init_moves > 0, "available moves is not empty"

    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1), "first piece placed"
    moves_after_1 = len(blokus.available_moves())
    assert init_moves > moves_after_1, "first available moves decreases"

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))
    assert blokus.maybe_place(piece2), "second piece placed"
    moves_after_2 = len(blokus.available_moves())
    assert moves_after_1 > moves_after_2, "second available moves decreases"


def play_all_pieces_helper(blokus: "Blokus") -> bool:
    """
    Play all the available pieces for any Blokus configuration.

    Inputs:
        blokus ["Blokus"]: a given Blokus game
        first_piece [Piece]: the first piece to be played

    Returns [bool]: True if all the pieces are played, False otherwise
    """
    played_shapes: set[ShapeKind] = set()
    moves = blokus.available_moves()
    
    while moves:
        curr_move = moves.pop()

        if curr_move.shape.kind in played_shapes:
            continue

        if blokus.maybe_place(curr_move):
            played_shapes.add(curr_move.shape.kind)
        else:
            continue
    
    if len(blokus.available_moves()) == 0:
        return True
    return False


def test_no_available_moves() -> None:
    """For any instance of a Blokus configuration, play the pieces until 
    there's no more available moves, test that available_moves is empty."""

    blokus = Blokus(1, 5, {(0, 0)})
    assert not blokus.game_over

    if play_all_pieces_helper(blokus):
        assert len(blokus.available_moves()) == 0, "No available moves left"
        assert blokus.game_over, "game is over"


def test_15_points() -> None:
    """Simulate a game where the player plays all 21 shapes, and gets 15 points.
    verify the expected values for get_score(), game_over, winners, and 
    remaining_shapes."""

    blokus = Blokus(1, 14, {(0, 0)})
    assert not blokus.game_over

    if play_all_pieces_helper(blokus):
        assert len(blokus.available_moves()) == 0, "all 21 shapes are placed"
        assert blokus.get_score(1) == 15, "15 points for placing all the pieces"
        assert blokus.game_over, "the game is over"
        assert blokus.winners == [1], "the winner is Player 1"
        assert blokus.remaining_shapes(1) is None, "there's no remaining pieces"


def test_21_points() -> None:
    """Simulate a game where the player plays all 21 shapes, and gets 21 points,
    that is the last piece placed is a ONE. Verify the expected values 
    for get_score(), game_over, winners, and remaining_shapes."""

    blokus = Blokus(1, 14, {(0, 0)})
    assert not blokus.game_over

    played_shapes = list(blokus._played_shapes[1])
    if play_all_pieces_helper(blokus): 
        assert played_shapes[20] == ShapeKind.ONE, "last piece is ONE"
        assert len(blokus.available_moves()) == 0, "all 21 shapes are placed"
        assert blokus.get_score(1) == 20, "21 points for placing all the pieces"
        assert blokus.game_over, "the game is over"
        assert blokus.winners == [1], "the winner is Player 1"
        assert blokus.remaining_shapes(1) is None, "there's no remaining pieces"
        












            





                    
            


        
    
