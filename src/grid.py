"""
Convert Grid values to and from strings
"""
from base import BlokusBase, Grid
from piece import Point
from typing import Optional
from shape_definitions import ShapeKind, definitions
from piece import Point, Shape, Piece
from blokus import Blokus

import pytest
from textwrap import dedent

def grid_to_string(grid: Grid) -> str:
    """
    Convert a grid to its string representation

    Inputs:
        grid [Grid]: the given grid
    
    Returns [str]: the string representation
    """
    size = len(grid)
    lines = []

    column_index = " " + " ".join(str(i) for i in range(size))
    lines.append(column_index)
    column_border = "|" * (2 * size + 4)
    lines.append(column_border)
    
    for i, row in enumerate(grid):
        line = f"{i}" + "|" * 2
        for cell in row:
            if cell is None:
                line += " "
            else:
                player, shape = cell
                shape_char = shape.value
                if player == 1:
                    line += f"{shape_char}"
                else:
                    line += f"{shape_char}"

        line += "|" * 2
        lines.append(line)
    
    lines.append(column_border)
    return "\n".join(lines)


def string_to_grid(s: str) -> Grid:
    """Convert a string representation to a grid"""
    
    lines = s.strip().split('\n')
    size = len(lines) - 3
    grid = [[None] * size for _ in range(size)]

    for i in range(size):
        line = lines[i + 2][2:-1]
        for j in range(size):
            char = line[2 * j:2 * j + 2].strip()
            if char:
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
    s = """
    0 1 2 3 4             
  ||||||||||||||        
0 ||1         ||      
1 ||  2 2     ||      
2 ||          ||      
3 ||          ||
4 ||          ||      
  ||||||||||||||
  """
    
    assert dedent(s).strip() == grid_to_string(grid)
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
    s = """
        0 1 2 3 4 5 6 7 8 9
      ||||||||||||||||||||||||
    0 ||T T                 ||
    1 ||    C C             ||
    2 ||    C               ||
    3 ||                    ||
    4 ||                    ||
    5 ||                    ||
    6 ||                    ||
    7 ||                    ||
    8 ||                    ||
    9 ||                    ||
      ||||||||||||||||||||||||
    """

    assert dedent(s).strip() == grid_to_string(grid)
    assert grid == string_to_grid(grid_to_string(grid))



    

