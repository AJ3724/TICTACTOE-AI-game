class AlphaBeta:
    def __init__(self):
        self.logger = None

    def set_logger(self, logger):
        self.logger = logger

    def evaluate(self, board, ai_player, human_player):
        """
        Evaluate the board state
        10 if AI wins, -10 if human wins, 0 for draw
        """
        # Check rows
        for row in range(3):
            if board[row][0] == board[row][1] == board[row][2] != "":
                if board[row][0] == ai_player:
                    return 10
                elif board[row][0] == human_player:
                    return -10

        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != "":
                if board[0][col] == ai_player:
                    return 10
                elif board[0][col] == human_player:
                    return -10

        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != "":
            if board[0][0] == ai_player:
                return 10
            elif board[0][0] == human_player:
                return -10

        if board[0][2] == board[1][1] == board[2][0] != "":
            if board[0][2] == ai_player:
                return 10
            elif board[0][2] == human_player:
                return -10

        # If no winner, return 0 (draw)
        return 0

    def is_moves_left(self, board):
        """Check if there are moves left on the board"""
        for row in range(3):
            for col in range(3):
                if board[row][col] == "":
                    return True
        return False

    def alpha_beta(self, board, depth, is_max, alpha, beta, ai_player, human_player):
        """
        Alpha-Beta pruning algorithm for Tic Tac Toe
        Returns the best score for the current board state
        """
        score = self.evaluate(board, ai_player, human_player)

        # If either player has won, return score
        if score == 10:
            return score - depth
        if score == -10:
            return score + depth

        # If no moves left, it's a draw
        if not self.is_moves_left(board):
            return 0

        # If maximizer's move
        if is_max:
            best = float('-inf')

            # Try all cells
            for row in range(3):
                for col in range(3):
                    # Check if cell is empty
                    if board[row][col] == "":
                        # Make the move
                        board[row][col] = ai_player

                        # Recursively compute best score, considering pruning
                        best = max(best, self.alpha_beta(board, depth + 1, False, alpha, beta, ai_player, human_player))

                        # Undo the move
                        board[row][col] = ""

                        # Update alpha
                        alpha = max(alpha, best)

                        # Alpha-Beta pruning
                        if beta <= alpha:
                            break

            return best

        # If minimizer's move
        else:
            best = float('inf')

            # Try all cells
            for row in range(3):
                for col in range(3):
                    # Check if cell is empty
                    if board[row][col] == "":
                        # Make the move
                        board[row][col] = human_player

                        # Recursively compute best score, considering pruning
                        best = min(best, self.alpha_beta(board, depth + 1, True, alpha, beta, ai_player, human_player))

                        # Undo the move
                        board[row][col] = ""

                        # Update beta
                        beta = min(beta, best)

                        # Alpha-Beta pruning
                        if beta <= alpha:
                            break

            return best

    def find_best_move(self, board, ai_player, human_player):
        """
        Find the best move for the AI
        Returns (row, col) or None if no move is possible
        """
        best_val = float('-inf')
        best_move = None

        if self.logger:
            self.logger.log(f"Evaluating moves with Alpha-Beta pruning")

        # Try all possible moves
        for row in range(3):
            for col in range(3):
                # Check if cell is empty
                if board[row][col] == "":
                    # Make the move
                    board[row][col] = ai_player

                    # Compute value for this move
                    move_val = self.alpha_beta(board, 0, False, float('-inf'), float('inf'), ai_player, human_player)

                    # Log move evaluation
                    if self.logger:
                        self.logger.log(f"Move ({row}, {col}) value: {move_val}")

                    # Undo the move
                    board[row][col] = ""

                    # If better move found, update best
                    if move_val > best_val:
                        best_move = (row, col)
                        best_val = move_val

        return best_move