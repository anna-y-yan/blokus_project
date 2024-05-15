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



def string_to_grid(s: str) -> Grid:
    pass