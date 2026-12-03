import pygame
from Board import Board
from Player import Player
from constants import *
from utils_functions import *


def main():
    pygame.init()
    
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    window.fill(WINDOW_BACKGROUND)
    pygame.display.set_caption("Quoridor")
    board = Board(window)
    
    clock = pygame.time.Clock()

    # player1_position = (0, GRID_COL // 2)
    # player2_position = (GRID_ROW - 1, GRID_COL // 2)
    player1_position = (5, 5)
    player2_position = (6, 5)

    PLAYER_WALLS = TOTAL_WALLS // 2

    player1 = Player("green", player1_position, PLAYER1_COLOR, GRID_ROW - 1, PLAYER_WALLS)
    player2 = Player("red", player2_position, PLAYER2_COLOR, 0, PLAYER_WALLS)
    current_player, next_player = player1, player2

    preview_color = LEGAL_WALL_COLOR
    wall_orientation = 'h'
    is_wall_legal = False

    running = True
    
    while running:
        clock.tick(60)

        # highlight moves for legal moves

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            legal_moves = board.get_legal_moves(
                current_player.get_position(),
                next_player.get_position()
            )
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_h:
                    wall_orientation = 'h'
                elif event.key == pygame.K_v:
                    wall_orientation = 'v'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_position = event.pos
                    current_position = current_player.get_position()
                    new_position = pixels_to_cells(mouse_position)
                    wall_position = pixels_to_wall_position(mouse_position, wall_orientation)
                    
                    if is_wall_legal:
                        current_player.add_wall()
                        board.add_wall(wall_position, wall_orientation)
                        # Switching
                        current_player, next_player = next_player, current_player

                    elif board.is_legal_move(current_position, new_position, next_player.get_position()):
                        current_player.set_position(new_position)
                        # Switching
                        current_player, next_player = next_player, current_player
                    print("the turn now is", current_player.name)


        
        mouse_position = pygame.mouse.get_pos()
        wall_position = pixels_to_wall_position(mouse_position, wall_orientation)
        is_wall_legal = board.is_wall_legal(wall_position, wall_orientation)

        
        if is_wall_legal:
            preview_color = LEGAL_WALL_COLOR
        else:
            preview_color = ILLEGAL_WALL_COLOR
        
        
        # Rendering
        window.fill(WINDOW_BACKGROUND)
        board.draw_board()
        board.draw_walls()
        board.draw_legal_moves(legal_moves)

        board.draw_wall_preview(wall_position, wall_orientation, preview_color)
        board.draw_player(player1, PLAYER_RADIUS)
        board.draw_player(player2, PLAYER_RADIUS)        
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
    
