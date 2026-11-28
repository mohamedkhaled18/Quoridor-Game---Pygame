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

    player1 = Player("green", player1_position, PLAYER1_COLOR, PLAYER_WALLS)
    player2 = Player("red", player2_position, PLAYER2_COLOR, PLAYER_WALLS)
    current_player, next_player = player1, player2

    print("the turn now is", current_player.name)

    preview_color = LEGAL_WALL_COLOR
    wall_orientation = 'h'
    is_wall_legal = False
    is_at_bounds = False

    running = True
    
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_h:
                    wall_orientation = 'h'
                elif event.key == pygame.K_v:
                    wall_orientation = 'v'

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_position = event.pos
                    old_position = current_player.get_position()
                    new_position = pixels_to_cells(mouse_position)
                    wall_position = pixels_to_wall_position(mouse_position, wall_orientation)
                    
                    if is_wall_legal:
                        current_player.add_wall(wall_position, wall_orientation)
                        board.add_wall(wall_position, wall_orientation)
                        print(f"{player1.name} player's walls left: {PLAYER_WALLS - current_player.used_number_of_walls()}")
                        print(f"{player2.name} player's walls left: {PLAYER_WALLS - next_player.used_number_of_walls()}")
                    
                    elif new_position is not None:
                        if is_adjacent(current_player.get_position(), new_position):
                            if new_position == next_player.get_position():
                                row, col = new_position
                                # Jumping
                                n_row, n_col = new_position
                                p_row, p_col = current_player.get_position()
                                row_diff, col_diff = 0, 0
                                
                                if 0 < row < GRID_ROW - 1:
                                    # - => upper row
                                    # + => lower row
                                    row_diff = n_row - p_row
                                if 0 < col < GRID_COL - 1:
                                    # - => left col
                                    # + => right col
                                    col_diff = n_col - p_col
                                
                                if row_diff + col_diff != 0:
                                    if row_diff != 0:
                                        new_position = (new_position[0] + row_diff, new_position[1])
                                    if col_diff != 0:
                                        new_position = (new_position[0], new_position[1] + col_diff)
                                else: 
                                    print("same position")
                                    new_position = old_position
                            current_player.set_position(new_position)  

                    current_player, next_player = next_player, current_player
        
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
        board.draw_wall_preview(wall_position, wall_orientation, preview_color)
        board.draw_player(player1, PLAYER_RADIUS)
        board.draw_player(player2, PLAYER_RADIUS)        
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
    
