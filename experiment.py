"""
Quoridor AI experiments.

Run from the repository root:
    python experiment.py

The script compares Minimax and Alpha-Beta at depths 1, 2 and 3,
then evaluates Alpha-Beta against Random and Greedy opponents.
"""

import random
from statistics import mean
from time import perf_counter

from Game.GameState import GameState
from AI.minimax import minimax
from AI.alpha_beta import alpha_beta


DEPTHS = (1, 2, 3)
HEURISTICS = ("h1", "h2")
WARMUP_RUNS = 1
TEST_RUNS = 3

TOURNAMENT_DEPTH = 2
GAMES_PER_OPPONENT = 6
MAX_PLIES = 200
RANDOM_SEED = 42


def benchmark_search_algorithms():
    print("\n========== MINIMAX vs ALPHA-BETA ==========")

    for heuristic in HEURISTICS:
        for depth in DEPTHS:
            minimax_times = []
            alpha_beta_times = []
            minimax_nodes = []
            alpha_beta_nodes = []
            pruned_actions = []
            scores_match = []

            for _ in range(WARMUP_RUNS):
                state = GameState()
                minimax(state, depth, True, True, heuristic)
                alpha_beta(state, depth, True, True, heuristic=heuristic)

            for run in range(TEST_RUNS):
                state = GameState()

                stats_minimax = {"nodes": 0}
                start = perf_counter()
                score_minimax = minimax(
                    state, depth, True, True,
                    heuristic, stats_minimax
                )
                minimax_times.append(perf_counter() - start)

                stats_ab = {"nodes": 0, "pruned_actions": 0}
                start = perf_counter()
                score_ab = alpha_beta(
                    state, depth, True, True,
                    heuristic=heuristic,
                    stats=stats_ab
                )
                alpha_beta_times.append(perf_counter() - start)

                minimax_nodes.append(stats_minimax["nodes"])
                alpha_beta_nodes.append(stats_ab["nodes"])
                pruned_actions.append(stats_ab["pruned_actions"])
                scores_match.append(score_minimax == score_ab)

            print(
                f"\nHeuristic={heuristic.upper()} | Depth={depth} | "
                f"Runs={TEST_RUNS}"
            )
            print(f"Minimax avg time: {mean(minimax_times):.4f}s")
            print(f"Alpha-Beta avg time: {mean(alpha_beta_times):.4f}s")
            print(f"Minimax avg nodes: {mean(minimax_nodes):.1f}")
            print(f"Alpha-Beta avg nodes: {mean(alpha_beta_nodes):.1f}")
            print(f"Avg pruned actions: {mean(pruned_actions):.1f}")
            print(f"Scores match in every run: {all(scores_match)}")


def choose_random_action(state, rng):
    actions = state.get_legal_actions()
    return rng.choice(actions) if actions else None


def choose_greedy_action(state, is_player1):
    actions = state.get_legal_actions()
    best_action = None
    best_score = float("-inf")

    for action in actions:
        candidate = state.clone()
        if not candidate.apply_action(action):
            continue

        score = candidate.evaluate(is_player1, "h1")
        if score > best_score:
            best_score = score
            best_action = action

    return best_action


def choose_search_action(state, is_player1, depth):
    actions = state.get_legal_actions()
    best_action = None
    best_score = float("-inf")
    alpha = float("-inf")

    for action in actions:
        candidate = state.clone()
        if not candidate.apply_action(action):
            continue

        score = alpha_beta(
            candidate,
            depth - 1,
            is_player1,
            False,
            alpha=alpha,
            heuristic="h1"
        )

        if score > best_score:
            best_score = score
            best_action = action

        alpha = max(alpha, best_score)

    return best_action


def play_game(opponent_name, search_is_player1, depth, seed):
    rng = random.Random(seed)
    state = GameState(
        player1_name="Search AI" if search_is_player1 else opponent_name,
        player2_name=opponent_name if search_is_player1 else "Search AI"
    )

    for _ in range(MAX_PLIES):
        if state.winner is not None:
            break

        is_player1_turn = state.current_player is state.player1
        is_search_turn = is_player1_turn == search_is_player1

        if is_search_turn:
            action = choose_search_action(state, search_is_player1, depth)
        elif opponent_name == "Random":
            action = choose_random_action(state, rng)
        else:
            action = choose_greedy_action(state, not search_is_player1)

        if action is None or not state.apply_action(action):
            # A policy that cannot produce a legal action loses this game.
            return "opponent" if is_search_turn else "search"

    if state.winner is None:
        return "draw"

    search_player = state.player1 if search_is_player1 else state.player2
    return "search" if state.winner is search_player else "opponent"


def run_tournament():
    print("\n========== AI WIN-RATE EXPERIMENTS ==========")
    print(
        f"Alpha-Beta depth={TOURNAMENT_DEPTH}, "
        f"games per opponent={GAMES_PER_OPPONENT}"
    )

    for opponent in ("Random", "Greedy"):
        results = {"search": 0, "opponent": 0, "draw": 0}

        for game_index in range(GAMES_PER_OPPONENT):
            # Alternate starting sides to reduce first-player bias.
            search_is_player1 = game_index % 2 == 0
            result = play_game(
                opponent,
                search_is_player1,
                TOURNAMENT_DEPTH,
                RANDOM_SEED + game_index
            )
            results[result] += 1

        total = GAMES_PER_OPPONENT
        win_rate = 100 * results["search"] / total
        draw_rate = 100 * results["draw"] / total

        print(f"\nAlpha-Beta vs {opponent}")
        print(f"Search AI wins: {results['search']}")
        print(f"{opponent} wins: {results['opponent']}")
        print(f"Draws: {results['draw']}")
        print(f"Search AI win rate: {win_rate:.1f}%")
        print(f"Draw rate: {draw_rate:.1f}%")


if __name__ == "__main__":
    random.seed(RANDOM_SEED)
    benchmark_search_algorithms()
    run_tournament()
