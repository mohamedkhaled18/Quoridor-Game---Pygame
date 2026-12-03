from constants import *
from utils_functions import *
import pygame

class Renderer:
    
    def __init__(self, window):
        self.window = window
    
    def draw_board(self):
        for row in range(GRID_ROW):
            for col in range(GRID_COL):
                rect = pygame.Rect(
                    OFFSET_X + col * SQUARE_SIZE,
                    OFFSET_Y + row * SQUARE_SIZE,
                    SQUARE_SIZE,
                    SQUARE_SIZE,
                )
                pygame.draw.rect(self.window, GRID_COLOR, rect, BORDER_WIDTH)

    def draw_player(self, player):
        p_center = center(player.position)
        pygame.draw.circle(self.window, player.color, p_center, PLAYER_RADIUS)
    
    def draw_wall(self, position, orientation, color=WALL_COLOR):
    
        if orientation.lower() not in ['h', 'v']:
            return

        row, col = position
        x = OFFSET_X + SQUARE_SIZE * col
        y = OFFSET_Y + SQUARE_SIZE * row
        width, height = 0, 0
        
        if orientation.lower() == 'h':
            width = WALL_LENGTH * SQUARE_SIZE
            height = WALL_THICKNESS
            y += SQUARE_SIZE - WALL_THICKNESS // 2
        else:
            width = WALL_THICKNESS
            height = WALL_LENGTH * SQUARE_SIZE
            x += SQUARE_SIZE - WALL_THICKNESS // 2
            
        rect = pygame.Rect(x, y , width, height)
        pygame.draw.rect(self.window, color, rect)
        
    def draw_walls(self, board):
        for wall in board.v_walls:
            self.draw_wall(wall, 'v')
            
        for wall in board.h_walls:
            self.draw_wall(wall, 'h')
            
    def draw_wall_preview(self, position, orientation, color=LEGAL_WALL_COLOR):
        if position is not None:
            self.draw_wall(position, orientation, color)
            
    def draw_legal_moves(self, legal_moves):
        for position in legal_moves:
            pygame.draw.circle(
                self.window,
                LEGAL_MOVE_COLOR,
                center(position),
                PLAYER_RADIUS
            )