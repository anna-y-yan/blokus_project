"""
Convert Grid values to and from strings
"""
from base import BlokusBase
from typing import Optional
from shape_definitions import ShapeKind, definitions
from piece import Point, Shape, Piece
from blokus import Blokus

import pytest
from textwrap import dedent

Cell = Optional[tuple[int, ShapeKind]]
Grid = list[list[Cell]]

def grid_to_string(grid: Grid) -> str:
    """
    Convert a grid to its string representation

    Inputs:
        grid [Grid]: the given grid
    
    Returns [str]: the string representation
    """
    size = len(grid)
    lines: list[str] = []

    column_index = (" " * 4) + (" ").join(str(i % 10) for i in range(size))
    lines.append(column_index)
    column_border = (" " * 2) + "|" * (2 * size + 4)
    lines.append(column_border)
    
    for i, row in enumerate(grid):
        line = f"{i % 10} ||"
        for cell in row:
            if cell is None:
                line += " " * 2
            else:
                player, shape = cell
                shape_char = shape.value
                if player == 1:
                    line += f"{shape_char}" + " "

                elif player == 2:
                    line += f" {shape_char}"

        line += "||" 
        lines.append(line) 
    
    lines.append(column_border)
    return "\n".join(lines)


def string_to_grid(s: str) -> Grid:
    """
    Convert a string representation to a grid

    Inputs:
        s [str]: the given string representation of a grid
    
    Returns [Grid]: the converted grid
    """
    
    lines: list[str] = list(map(lambda n: n.strip(), s.split("\n")))
    size = len(lines) - 3
    grid: Grid = [[None] * size for _ in range(size)]
    new_line = lines[2:-1]

    for i, row in enumerate(new_line):
        line = row[4:-2]
        for j in range(size):
            char = line[2 * j: 2 * j + 2]
            if char.strip():
                if char[0] != ' ':
                    player = 1
                    shape_char = char[0]
                else:
                    player = 2
                    shape_char = char[1]
                shape_kind = ShapeKind(shape_char)
                grid[i][j] = (player, shape_kind)

    return grid


def test_grid_1() -> None:
    """For an instance of one-player Blokus configuration, test
    that grid_to_string function works"""

    blokus = Blokus(1, 5, {(0, 0)})
    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.TWO])
    piece2.set_anchor((1, 1))
    assert blokus.maybe_place(piece2)

    grid = blokus.grid
    s = """0 1 2 3 4
      ||||||||||||||        
    0 ||1         ||      
    1 ||  2 2     ||      
    2 ||          ||      
    3 ||          ||
    4 ||          ||      
      ||||||||||||||"""
    
    expect = list(map(lambda n: n.strip(), s.split("\n")))
    test = list(map(lambda n: n.strip(), grid_to_string(grid).split("\n")))
    assert expect == test
    assert grid == string_to_grid(grid_to_string(grid))

def test_grid_2() -> None:
    """for an instance of one player blokus configuration, test that 
    grid_to_string function works"""

    blokus = Blokus(1, 10, {(0, 0)})
    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.TWO])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.C])
    piece2.set_anchor((1, 2))
    assert blokus.maybe_place(piece2)

    grid = blokus.grid
    s = """0 1 2 3 4 5 6 7 8 9
      ||||||||||||||||||||||||
    0 ||2 2                 ||
    1 ||    C C             ||
    2 ||    C               ||
    3 ||                    ||
    4 ||                    ||
    5 ||                    ||
    6 ||                    ||
    7 ||                    ||
    8 ||                    ||
    9 ||                    ||
      ||||||||||||||||||||||||"""

    expect = list(map(lambda n: n.strip(), s.split("\n")))
    test = list(map(lambda n: n.strip(), grid_to_string(grid).split("\n")))
    assert expect == test
    assert grid == string_to_grid(grid_to_string(grid))

def test_grid_3() -> None:
    """for an instance of one player blokus configuration, test that 
    grid_to_string function works"""

    blokus = Blokus(1, 14, {(0, 0)})
    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.FOUR])
    piece1.set_anchor((0, 1))
    assert blokus.maybe_place(piece1)

    piece2 = Piece(blokus.shapes[ShapeKind.LETTER_O])
    piece2.set_anchor((1, 4))
    assert blokus.maybe_place(piece2)

    grid = blokus.grid
    s = """0 1 2 3 4 5 6 7 8 9 0 1 2 3
      ||||||||||||||||||||||||||||||||
    0 ||4 4 4 4                     ||
    1 ||        O O                 ||
    2 ||        O O                 ||
    3 ||                            ||
    4 ||                            ||
    5 ||                            ||
    6 ||                            ||
    7 ||                            ||
    8 ||                            ||
    9 ||                            ||
    0 ||                            ||
    1 ||                            ||
    2 ||                            ||
    3 ||                            ||
      |||||||||||||||||||||||||||||||| """

    expect = list(map(lambda n: n.strip(), s.split("\n")))
    test = list(map(lambda n: n.strip(), grid_to_string(grid).split("\n")))
    assert expect == test
    assert grid == string_to_grid(grid_to_string(grid))


def test_grid_4() -> None:
    """for an instance of a two-player blokus configuration, test 
    that grid_to_string functions work"""

    blokus = Blokus(2, 10, {(0, 0), (9, 9)})
    assert blokus.num_players == 2

    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.ONE])
    piece1.set_anchor((0, 0))
    assert blokus.maybe_place(piece1)

    assert blokus.curr_player == 2
    piece2 = Piece(blokus.shapes[ShapeKind.ONE])
    piece2.set_anchor((9, 9))
    assert blokus.maybe_place(piece2)

    assert blokus.curr_player == 1
    piece12 = Piece(blokus.shapes[ShapeKind.C])
    piece12.set_anchor((1, 1))
    assert blokus.maybe_place(piece12)

    assert blokus.curr_player == 2
    piece21 = Piece(blokus.shapes[ShapeKind.SEVEN])
    piece21.set_anchor((7, 8))
    assert blokus.maybe_place(piece21)

    grid = blokus.grid
    s = """0 1 2 3 4 5 6 7 8 9 
      ||||||||||||||||||||||||
    0 ||1                   ||
    1 ||  C C               ||
    2 ||  C                 ||
    3 ||                    ||
    4 ||                    ||
    5 ||                    ||
    6 ||               7 7  ||
    7 ||                 7  ||
    8 ||                 7  ||
    9 ||                   1||
      ||||||||||||||||||||||||"""

    expect = list(map(lambda n: n.strip(), s.split("\n")))
    test = list(map(lambda n: n.strip(), grid_to_string(grid).split("\n")))
    assert expect == test
    assert grid == string_to_grid(grid_to_string(grid))


def test_grid_5() -> None:
    """for an instance of two-player blokus configuration, test that
    grid_to_string functions work"""

    blokus = Blokus(2, 20, {(0, 0), (0, 19)})
    assert blokus.num_players == 2

    assert blokus.curr_player == 1
    piece1 = Piece(blokus.shapes[ShapeKind.SEVEN])
    piece1.set_anchor((1, 1))
    assert blokus.maybe_place(piece1)

    assert blokus.curr_player == 2
    piece2 = Piece(blokus.shapes[ShapeKind.LETTER_O])
    piece2.set_anchor((0, 18))
    assert blokus.maybe_place(piece2)

    assert blokus.curr_player == 1
    piece12 = Piece(blokus.shapes[ShapeKind.A])
    piece12.set_anchor((4, 2))
    assert blokus.maybe_place(piece12)

    assert blokus.curr_player == 2
    piece21 = Piece(blokus.shapes[ShapeKind.T])
    piece21.set_anchor((3, 16))
    assert blokus.maybe_place(piece21)

    grid = blokus.grid
    s = """0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9    
      ||||||||||||||||||||||||||||||||||||||||||||
    0 ||7 7                                  O O||
    1 ||  7                                  O O||
    2 ||  7                            T T T    ||
    3 ||    A                            T      ||
    4 ||  A A A                          T      ||
    5 ||                                        ||
    6 ||                                        ||
    7 ||                                        ||
    8 ||                                        ||
    9 ||                                        ||
    0 ||                                        ||
    1 ||                                        ||
    2 ||                                        ||
    3 ||                                        ||
    4 ||                                        ||
    5 ||                                        ||
    6 ||                                        ||
    7 ||                                        ||
    8 ||                                        ||
    9 ||                                        ||
      ||||||||||||||||||||||||||||||||||||||||||||"""

    expect = list(map(lambda n: n.strip(), s.split("\n")))
    test = list(map(lambda n: n.strip(), grid_to_string(grid).split("\n")))
    assert expect == test
    assert grid == string_to_grid(grid_to_string(grid))

