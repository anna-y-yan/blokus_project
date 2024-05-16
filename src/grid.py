"""
Convert Grid values to and from strings
"""
from base import BlokusBase, Grid
from piece import Point
from typing import Optional
from shape_definitions import ShapeKind, definitions
from piece import Point, Shape, Piece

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
    column_border = " " + " " + "|" * (2 * size + 2)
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