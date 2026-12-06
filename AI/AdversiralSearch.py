
class AdversarialSearch:

    def __init__(self, state, depth):
        self.state = state
        self.depth = depth


    def minimax(self, current_state, depth, is_AI_player1, is_AI_turn):

        # Terminal state
        if current_state.winner is not None:
            AI_player = (
                current_state.player1
                if is_AI_player1
                else current_state.player2
            )

            if current_state.winner == AI_player:
                return 100000 + depth

            return -100000 - depth

        if depth <= 0:
            return current_state.evaluate(is_AI_player1)

        if is_AI_turn:
            initial_score = float("-inf")
        else:
            initial_score = float("inf")

        actions = current_state.get_legal_actions()

        if not actions:
            return current_state.evaluate(is_AI_player1)

        for action in actions:
            cloned_state = current_state.clone()

            if not cloned_state.apply_action(action):
                continue

            score = self.minimax(
                cloned_state,
                depth - 1,
                is_AI_player1,
                not is_AI_turn
            )

            if is_AI_turn:
                initial_score = max(initial_score, score)
            else:
                initial_score = min(initial_score, score)

        return initial_score


    def alpha_beta_pruning(self, current_state, depth, is_AI_player1, is_AI_turn, alpha=float("-inf"), beta=float("inf")):

        # Terminal state
        if current_state.winner is not None:
            AI_player = (
                current_state.player1
                if is_AI_player1
                else current_state.player2
            )

            if current_state.winner == AI_player:
                return 100000 + depth

            return -100000 - depth

        if depth <= 0:
            return current_state.evaluate(is_AI_player1)

        if is_AI_turn:
            initial_score = float("-inf")
        else:
            initial_score = float("inf")

        actions = current_state.get_legal_actions()

        if not actions:
            return current_state.evaluate(is_AI_player1)

        for action in actions:
            cloned_state = current_state.clone()

            if not cloned_state.apply_action(action):
                continue

            score = self.alpha_beta_pruning(
                cloned_state,
                depth - 1,
                is_AI_player1,
                not is_AI_turn,
                alpha,
                beta
            )

            if is_AI_turn:
                initial_score = max(initial_score, score)
                alpha = max(alpha, initial_score)

            else:
                initial_score = min(initial_score, score)
                beta = min(beta, initial_score)

            if alpha >= beta:
                break

        return initial_score


    def get_best_action(self, is_AI_player1):

        best_action = None
        best_score = float("-inf")

        actions = self.state.get_legal_actions()

        for action in actions:
            cloned_state = self.state.clone()

            if not cloned_state.apply_action(action):
                continue

            score = self.alpha_beta_pruning(
                cloned_state,
                self.depth - 1,
                is_AI_player1,
                False
            )

            if score > best_score:
                best_score = score
                best_action = action

        return best_action
