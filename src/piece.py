import random
from typing import List, Tuple
from config import COLORS

TETROMINOS = {
    'I': [['....','1111','....','....'], ['..1.','..1.','..1.','..1.']],
    'J': [['1..','111','...'], ['.11','.1.','.1.'], ['...','111','..1'], ['.1.','.1.','11.']],
    'L': [['..1','111','...'], ['.1.','.1.','.11'], ['...','111','1..'], ['11.','.1.','.1.']],
    'O': [['11','11']],
    'S': [['.11','11.','...'], ['.1.','.11','..1']],
    'T': [['.1.','111','...'], ['.1.','.11','.1.'], ['...','111','.1.'], ['.1.','11.','.1.']],
    'Z': [['11.','.11','...'], ['..1','.11','.1.']],
}
PIECES = list(TETROMINOS.keys())

class Piece:
    def __init__(self, shape: str=None):
        self.shape = shape or random.choice(PIECES)
        self.rotations: List[List[str]] = TETROMINOS[self.shape]
        self.rotation = 0
        self.pattern = self.rotations[self.rotation]
        self.x = 0
        self.y = 0
        self.color = COLORS[PIECES.index(self.shape)]

    def rotate(self):
        self.rotation = (self.rotation + 1) % len(self.rotations)
        self.pattern = self.rotations[self.rotation]

    def rotate_back(self):
        self.rotation = (self.rotation - 1) % len(self.rotations)
        self.pattern = self.rotations[self.rotation]

    def get_cells(self) -> List[Tuple[int,int]]:
        cells = []
        for r, row in enumerate(self.pattern):
            for c, ch in enumerate(row):
                if ch == '1':
                    cells.append((self.x + c, self.y + r))
        return cells

    def width(self):
        return len(self.pattern[0])

    def height(self):
        return len(self.pattern)

    def spawn_at_top(self, columns: int):
        self.x = columns // 2 - self.width() // 2
        self.y = 0  # začína na vrchole hracej plochy