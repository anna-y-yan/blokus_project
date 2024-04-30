"""
Blokus Class 
"""
from base import BlokusBase
from milestone1.src.piece import Point

class Blokus(BlokusBase):
    """
    Blokus Class for Game Logic
    """
    _num_players: int
    _size: int
    _start_positions: set[Point]

    def __init__(self, num_players: int, size: int, start_positions: set[tuple[int, int]]) -> None:
        super().__init__(num_players, size, start_positions)
    


