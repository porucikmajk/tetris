import pygame

def draw_board(surface, board, cell_size):
    """
    Nakreslí hraciu plochu.
    Očakáva, že board má atribút `grid`, čo je 2D pole buniek.
    """
    for y, row in enumerate(board.grid):  # použijeme board.grid
        for x, cell in enumerate(row):
            if cell:
                rect = pygame.Rect(x * cell_size, y * cell_size, cell_size, cell_size)
                pygame.draw.rect(surface, cell, rect.inflate(-2, -2))

def draw_piece(surface, piece, cell_size):
    """Nakreslí kus na hraciu plochu podľa jeho x, y"""
    for x, y in piece.get_cells():
        rect = pygame.Rect(x * cell_size, y * cell_size, cell_size, cell_size)
        pygame.draw.rect(surface, piece.color, rect.inflate(-2, -2))

def draw_piece_preview(surface, piece, cell_size):
    """
    Nakreslí kus do preview panelu (hold alebo next),
    ignoruje aktuálne x/y na hracej ploche.
    """
    for r, row in enumerate(piece.pattern):
        for c, ch in enumerate(row):
            if ch == '1':
                rect = pygame.Rect(c * cell_size, r * cell_size, cell_size, cell_size)
                pygame.draw.rect(surface, piece.color, rect.inflate(-2, -2))