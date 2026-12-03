import pygame

from Game.GameState import GameState
from UI.Renderer import Renderer
from constants import *
from utils_functions import *


def main():
    pygame.init()
    
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Quoridor")

    game_state = GameState()
    renderer = Renderer(window)

    clock = pygame.time.Clock()
    
    wall_position = None
    wall_orientation = 'h'
    can_place_wall = True
    running = True

    while running:
        clock.tick(60)
        
        mouse_position = pygame.mouse.get_pos()
        wall_position = pixels_to_wall_position(mouse_position, wall_orientation)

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
                    can_place_wall = game_state.place_wall(wall_position, wall_orientation)
                    new_position = pixels_to_cells(mouse_position)

                    if game_state.move_player(new_position):
                        if game_state.winner != None:
                            print(f"The winner is {game_state.winner.name}")
                            running = False


        legal_moves = game_state.board.get_legal_moves(
            game_state.current_player.get_position(),
            game_state.next_player.get_position()
        )
        
        is_wall_legal = game_state.board.is_wall_legal(wall_position, wall_orientation) and can_place_wall
        # not red in blocking path
        preview_color = (LEGAL_WALL_COLOR if is_wall_legal else ILLEGAL_WALL_COLOR)

        # Rendering
        window.fill(WINDOW_BACKGROUND)

        renderer.draw_board()
        renderer.draw_walls(game_state.board)
        renderer.draw_legal_moves(legal_moves)

        renderer.draw_wall_preview(
            wall_position,
            wall_orientation,
            preview_color
        )

        renderer.draw_player(game_state.current_player)
        renderer.draw_player(game_state.next_player)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()