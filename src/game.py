import pygame
import sys
from config import CELL_SIZE, COLUMNS, ROWS, SIDE_PANEL, FPS, BLACK, WHITE
from piece import Piece
from board import Board
from save_manager import save_highscore

class Game:
    def __init__(self):
        pygame.mixer.init()
        self.line_clear_sound = pygame.mixer.Sound('tetris_full.mp3')
        pygame.init()
        self.play_width = CELL_SIZE * COLUMNS
        self.play_height = CELL_SIZE * ROWS
        self.width = self.play_width + SIDE_PANEL
        self.height = self.play_height
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption('Tetris - modular')
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont('Arial', 18)

        self.board = Board()
        self.current = self.spawn_piece()
        self.next_piece = self.spawn_piece()

        self.hold_piece = None
        self.hold_used = False

        self.fall_time = 0.0
        self.fall_speed = 0.8
        self.level = 1
        self.score = 0
        self.lines = 0
        self.game_over = False
        self.paused = False

    def spawn_piece(self):
        p = Piece()
        p.spawn_at_top(COLUMNS)

        if not self.board.valid_position(p):
            self.game_over = True
            return None

        return p


    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()
                if event.key == pygame.K_p:
                    self.paused = not self.paused
                if not self.paused and not self.game_over:
                    if event.key == pygame.K_LEFT:
                        if self.board.valid_position(self.current, dx=-1):
                            self.current.x -= 1
                    elif event.key == pygame.K_RIGHT:
                        if self.board.valid_position(self.current, dx=1):
                            self.current.x += 1
                    elif event.key == pygame.K_UP:
                        self.current.rotate()
                        if not self.board.valid_position(self.current):
                            self.current.rotate_back()
                    elif event.key == pygame.K_DOWN:
                        if self.board.valid_position(self.current, dy=1):
                            self.current.y += 1
                    elif event.key == pygame.K_SPACE:
                        while self.board.valid_position(self.current, dy=1):
                            self.current.y += 1
                        self.lock_current()
                    elif event.key == pygame.K_c:
                        self.use_hold()

    def lock_current(self):
        self.board.lock_piece(self.current)
        cleared = self.board.clear_lines()
        if cleared:
            self.line_clear_sound.play()

            self.score += [0, 40, 100, 300, 1200][cleared] * self.level
            self.lines += cleared
            self.level = self.lines // 10 + 1
            self.fall_speed = max(0.05, 0.8 - (self.level - 1) * 0.07)

        # spawn next piece a kontrola Game Over
        self.current = self.next_piece
        self.current.spawn_at_top(COLUMNS)

        if not self.board.valid_position(self.current):
            self.game_over = True
            return

        self.next_piece = self.spawn_piece()
        self.hold_used = False

    def update(self, dt):
        if self.paused or self.game_over:
            return
        self.fall_time += dt
        if self.fall_time >= self.fall_speed:
            self.fall_time = 0
            if self.board.valid_position(self.current, dy=1):
                self.current.y += 1
            else:
                self.lock_current()
    
    def use_hold(self):
        if self.hold_used:
            return
        if self.hold_piece is None:
            self.hold_piece = self.current
            self.current = self.next_piece
            self.next_piece = self.spawn_piece()
        else:
            self.hold_piece, self.current = self.current, self.hold_piece
        self.current.spawn_at_top(COLUMNS)
        self.hold_used = True

    def render(self):
        self.screen.fill((30, 30, 30))  # tmavé pozadie
        play_surface = pygame.Surface((self.play_width, self.play_height))
        play_surface.fill((0, 0, 0))

        from renderer import draw_board, draw_piece, draw_piece_preview

        # nakresli hraciu plochu a aktuálny kus
        draw_board(play_surface, self.board, CELL_SIZE)
        draw_piece(play_surface, self.current, CELL_SIZE)
        self.screen.blit(play_surface, (0, 0))

        # pravý panel
        panel_x = self.play_width
        panel_width = SIDE_PANEL
        panel_surf = pygame.Surface((panel_width, self.height))
        panel_surf.fill((20, 20, 20))

        # Score, Level, Lines
        stats = [('Score', self.score), ('Level', self.level), ('Lines', self.lines)]
        for idx, (name, value) in enumerate(stats):
            panel_surf.blit(self.font.render(f'{name}: {value}', True, (255, 255, 255)), (20, 20 + idx * 30))

        # Hold kus
        panel_surf.blit(self.font.render('HOLD', True, (255, 255, 255)), (20, 120))
        if self.hold_piece:
            hold_surf = pygame.Surface((CELL_SIZE * 4, CELL_SIZE * 4))
            hold_surf.fill((0, 0, 0))
            draw_piece_preview(hold_surf, self.hold_piece, CELL_SIZE)
            panel_surf.blit(hold_surf, (20, 140))

        # Next kusy
        panel_surf.blit(self.font.render('NEXT', True, (255, 255, 255)), (20, 250))
        next_pieces = [self.next_piece]  # alebo fronta self.next_queue[:3]
        for i, piece in enumerate(next_pieces):
            surf = pygame.Surface((CELL_SIZE * 4, CELL_SIZE * 4))
            surf.fill((0, 0, 0))
            draw_piece_preview(surf, piece, CELL_SIZE)
            panel_surf.blit(surf, (20, 270 + i * 100))

        self.screen.blit(panel_surf, (panel_x, 0))

        # Pauza alebo Game Over
        if self.paused:
            surf = self.font.render('PAUSED - P to resume', True, (255, 255, 255))
            self.screen.blit(surf, (self.play_width//2 - surf.get_width()//2, self.play_height//2))
        if self.game_over:
            big = pygame.font.SysFont('Arial', 36)
            go = big.render('GAME OVER', True, (255, 255, 255))
            self.screen.blit(go, (self.play_width//2 - go.get_width()//2, self.play_height//2 - 40))

        pygame.display.flip()

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self.handle_input()
            self.update(dt)
            self.render()

            if self.game_over:
                save_highscore('PLAYER', self.score)
                pygame.time.wait(1000)
                return
            
    def show_menu(self):
        menu_active = True
        while menu_active:
            self.screen.fill((0, 0, 0))
            title_font = pygame.font.SysFont('Arial', 48)
            font = pygame.font.SysFont('Arial', 36)
            
            # Nadpis
            self.screen.blit(title_font.render('TETRIS', True, (255, 255, 255)), (self.width//2 - 100, 100))
            # Možnosti menu
            self.screen.blit(font.render('1. Start Game', True, (255, 255, 255)), (self.width//2 - 100, 250))
            self.screen.blit(font.render('2. Quit', True, (255, 255, 255)), (self.width//2 - 100, 300))
            
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1:
                        menu_active = False
                        pygame.mixer.init()
                        pygame.mixer.music.load('backround.mp3')
                        pygame.mixer.music.play(-1)  
                    elif event.key == pygame.K_2:
                        pygame.quit()
                        exit()

    def show_intro(self):
        pygame.mixer.init()
        pygame.mixer.music.load('menu_intro.mp3')
        pygame.mixer.music.play(-1)
        intro_active = True
        title_font = pygame.font.SysFont('Arial', 60)
        font = pygame.font.SysFont('Arial', 28)

        while intro_active:
            self.screen.fill((0, 0, 0))  # čierne pozadie

            # Názov
            title_surf = title_font.render('TETRIS', True, (255, 255, 0))
            self.screen.blit(title_surf, (self.width // 2 - title_surf.get_width() // 2, 100))

            # Ovládanie
            instructions = [
                'Arrow keys → move',
                'Up → rotate',
                'Down → soft drop',
                'Space → hard drop',
                'C → hold piece',
                'P → pause',
                '',
                'Press ENTER to start'
            ]
            for i, text in enumerate(instructions):
                instr_surf = font.render(text, True, (255, 255, 255))
                self.screen.blit(instr_surf, (self.width // 2 - instr_surf.get_width() // 2, 200 + i * 30))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        intro_active = False
