import pygame

from Game.GameState import GameState
from UI.Renderer import Renderer
from constants import *
from utils_functions import *
from AI.AdversiralSearch import AdversarialSearch

# Player1: human
# Player2: AI

def main():
    pygame.init()
    
    window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Quoridor")
    
    game_state= GameState()
    AI = AdversarialSearch(game_state, 2)

    renderer = Renderer(window)

    clock = pygame.time.Clock()
    
    wall_position = None
    wall_orientation = 'h'
    can_place_wall = True
    running = True

    while running:
        clock.tick(60)
        
        mouse_position = pygame.mouse.get_pos()
        wall_position = pixels_to_wall_position(mouse_position, wall_orientation) if game_state.board.total_walls_count() < TOTAL_WALLS else None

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
                    mouse_position = pygame.mouse.get_pos()

                    # restart button
                    if game_state.winner is not None:
                        restart_rect = renderer.get_restart_button_rect()

                        if restart_rect.collidepoint(mouse_position):
                            game_state = GameState()
                            ai = AdversarialSearch(game_state, 2)
                            wall_orientation = 'h'
                            can_place_wall = True

                        continue

                    # human
                    if game_state.current_player != game_state.player1:
                        continue

                    horizontal_rect, vertical_rect = renderer.get_wall_control_rects()

                    if horizontal_rect.collidepoint(mouse_position):
                        wall_orientation = 'h'
                        continue

                    if vertical_rect.collidepoint(mouse_position):
                        wall_orientation = 'v'
                        continue

                    wall_position = pixels_to_wall_position(
                        mouse_position,
                        wall_orientation
                    )

                    action_done = False

                    if wall_position is not None:
                        if game_state.place_wall(wall_position, wall_orientation):
                            action_done = True

                    # If no wall was placed, try moving
                    if not action_done:
                        new_position = pixels_to_cells(mouse_position)

                        if game_state.move_player(new_position):
                            print("Player moved:", new_position)

                    if game_state.winner is not None:
                        print(f"The winner is {game_state.winner.name}")



        legal_moves = game_state.board.get_legal_moves(
            game_state.current_player.get_position(),
            game_state.next_player.get_position()
        )
        
        is_wall_legal = game_state.board.is_wall_legal(wall_position, wall_orientation) and can_place_wall
        # not red in blocking path
        preview_color = (LEGAL_WALL_COLOR if is_wall_legal else ILLEGAL_WALL_COLOR)

        # AI Turn
        if (game_state.winner is None and game_state.current_player == game_state.player2):
            print("AI is thinking...")

            best_action = AI.get_best_action(False)

            if best_action is not None:
                game_state.apply_action(best_action)
                
                print("AI played:", best_action)

            if game_state.winner is not None:
                print(f"The winner is {game_state.winner.name}")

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
        
        renderer.draw_player_panel(
            game_state.player1,
            LEFT_PANEL_X,
            game_state.current_player == game_state.player1
        )

        renderer.draw_player_panel(
            game_state.player2,
            RIGHT_PANEL_X,
            game_state.current_player == game_state.player2
        )
        
        renderer.draw_wall_controls(wall_orientation)
        
        renderer.draw_top_bar(game_state.current_player)
        
        if game_state.winner is not None:
            renderer.draw_winner_screen(game_state.winner)
        
        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()