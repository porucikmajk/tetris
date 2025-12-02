from typing import List, Optional
from config import COLUMNS, ROWS

class Board:
    def __init__(self, columns: int = COLUMNS, rows: int = ROWS):
        self.columns = columns
        self.rows = rows
        self.grid: List[List[Optional[tuple]]] = [[None for _ in range(columns)] for _ in range(rows)]

    def empty(self):
        self.grid = [[None for _ in range(self.columns)] for _ in range(self.rows)]

    def valid_position(self, piece, dx=0, dy=0) -> bool:
        for x, y in piece.get_cells():
            nx, ny = x + dx, y + dy
            if nx < 0 or nx >= self.columns or ny >= self.rows:
                return False
            if ny >= 0 and self.grid[ny][nx] is not None:
                return False
        return True

    def lock_piece(self, piece):
        for x, y in piece.get_cells():
            if 0 <= y < self.rows:
                self.grid[y][x] = piece.color

    def clear_lines(self) -> int:
        new_grid = []
        cleared = 0

        for row in self.grid:
            if all(cell is not None for cell in row):
                cleared += 1
            else:
                new_grid.append(row)

        while len(new_grid) < self.rows:
            new_grid.insert(0, [None for _ in range(self.columns)])

        self.grid = new_grid
        return cleared

    def is_game_over(self) -> bool:
        return any(cell is not None for cell in self.grid[0])
