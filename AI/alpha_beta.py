def alpha_beta(current_state, depth, is_AI_player1, is_AI_turn, alpha=float("-inf"), beta=float("inf")):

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
            best_score = float("-inf")
        else:
            best_score = float("inf")

        actions = current_state.get_legal_actions()
        valid_action_found = False

        if not actions:
            return current_state.evaluate(is_AI_player1)

        for action in actions:
            cloned_state = current_state.clone()

            if not cloned_state.apply_action(action):
                continue
            
            valid_action_found = True

            score = alpha_beta(
                cloned_state,
                depth - 1,
                is_AI_player1,
                not is_AI_turn,
                alpha,
                beta
            )

            if is_AI_turn:
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

            else:
                best_score = min(best_score, score)
                beta = min(beta, best_score)

            if alpha >= beta:
                break
        
        return current_state.evaluate(is_AI_player1) if not valid_action_found else best_score