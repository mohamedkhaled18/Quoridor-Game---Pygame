
from Game.GameState import GameState

state = GameState()

print("Initial state:")
print("Player 1:", state.player1.get_position())
print("Player 2:", state.player2.get_position())
print("Current:", state.current_player.name)

# Player 1 moves down
print("\nPlayer 1 moves:")
print(state.move_player((1, 4)))
print("Current:", state.current_player.name)

# Player 2 moves up
print("\nPlayer 2 moves:")
print(state.move_player((7, 4)))
print("Current:", state.current_player.name)

# Player 1 moves down again
print("\nPlayer 1 moves:")
print(state.move_player((2, 4)))
print("Current:", state.current_player.name)

# Player 2 moves up again
print("\nPlayer 2 moves:")
print(state.move_player((6, 4)))
print("Current:", state.current_player.name)
