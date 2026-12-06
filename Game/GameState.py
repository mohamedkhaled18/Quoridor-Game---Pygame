from Game.Board import Board
from Game.Player import Player
from Game.pathfinding import shortest_path
from constants import *


class GameState:

    def __init__(self):
        self.board = Board()

        player1_position = (0, GRID_COL // 2)
        player2_position = (GRID_ROW - 1, GRID_COL // 2)

        player1 = Player(
            "green", player1_position,
            PLAYER1_COLOR, GRID_ROW - 1
        )
        
        player2 = Player(
            "red", player2_position,
            PLAYER2_COLOR, 0
        )
        
        self.player1 = player1
        self.player2 = player2
        
        self.current_player = player1
        self.next_player = player2
        
        self.winner = None
        
    def switch_turn(self):
        self.current_player, self.next_player = self.next_player, self.current_player
    
    def move_player(self, new_position):
        current_player = self.current_player
        next_player = self.next_player
        
        if self.board.is_move_legal(current_player.get_position(), new_position, next_player.get_position()):
            current_player.set_position(new_position)

            if current_player.has_won:
                self.winner = current_player
                return True
        
            self.switch_turn()
            return True

        return False
        
    def place_wall(self, position, orientation):
        current_player = self.current_player
        
        if current_player.current_number_of_walls() < 1 or not self.board.is_wall_legal(position, orientation):
            return False
        
        self.board.add_wall(position, orientation)
        
        for player in [current_player, self.next_player]:
            if shortest_path(self.board, player.get_position(), player.goal_row) == None:
                    self.board.remove_wall(position, orientation)
                    return False
        
        current_player.add_wall()
        self.switch_turn()
        return True
        
    def get_legal_actions(self):
        legal_actions = []
        
        #moves
        legal_moves = self.board.get_legal_moves(self.current_player.get_position(), self.next_player.get_position())
        for legal_move in legal_moves:
            legal_actions.append(("move", legal_move))
        
        # walls
        for row in range(GRID_ROW):
            for col in range(GRID_COL):
                for orientation in ['v', 'h']:
                    position = (row, col)
                    if self.board.is_wall_legal(position, orientation):
                        legal_actions.append(("wall", position, orientation))
                        
        return legal_actions