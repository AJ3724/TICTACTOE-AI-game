class MinMax:
    def __init__(self):
        pass

    def evaluate(self, board):
        """
        Evaluate the board:
        +10 for AI win, -10 for human win, 0 for tie or ongoing
        """
        # Check rows for victory
        for row in range(3):
            if board[row][0] == board[row][1] == board[row][2] != "":
                if board[row][0] == self.ai_player:
                    return 10
                elif board[row][0] == self.human_player:
                    return -10

        # Check columns for victory
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != "":
                if board[0][col] == self.ai_player:
                    return 10
                elif board[0][col] == self.human_player:
                    return -10

        # Check diagonals for victory
        if board[0][0] == board[1][1] == board[2][2] != "":
            if board[0][0] == self.ai_player:
                return 10
            elif board[0][0] == self.human_player:
                return -10

        if board[0][2] == board[1][1] == board[2][0] != "":
            if board[0][2] == self.ai_player:
                return 10
            elif board[0][2] == self.human_player:
                return -10

        # No winner yet or tie
        return 0

    def is_moves_left(self, board):
        """Check if there are any empty spaces left on the board"""
        for row in range(3):
            for col in range(3):
                if board[row][col] == "":
                    return True
        return False

    def minimax(self, board, depth, is_maximizing, alpha, beta):
        """
        Minimax algorithm with alpha-beta pruning
        Returns the best score for the current state
        """
        score = self.evaluate(board)

        # If Maximizer or Minimizer has won, return score
        if score == 10 or score == -10:
            return score

        # If no more moves left, it's a tie
        if not self.is_moves_left(board):
            return 0

        # If this is maximizer's move
        if is_maximizing:
            best_score = -1000

            # Try all possible moves
            for row in range(3):
                for col in range(3):
                    if board[row][col] == "":
                        # Make the move
                        board[row][col] = self.ai_player

                        # Recursively compute score for this move
                        best_score = max(best_score, self.minimax(board, depth + 1, False, alpha, beta))

                        # Undo the move
                        board[row][col] = ""

                        # Alpha-beta pruning
                        alpha = max(alpha, best_score)
                        if beta <= alpha:
                            break

            return best_score

        # If this is minimizer's move
        else:
            best_score = 1000

            # Try all possible moves
            for row in range(3):
                for col in range(3):
                    if board[row][col] == "":
                        # Make the move
                        board[row][col] = self.human_player

                        # Recursively compute score for this move
                        best_score = min(best_score, self.minimax(board, depth + 1, True, alpha, beta))

                        # Undo the move
                        board[row][col] = ""

                        # Alpha-beta pruning
                        beta = min(beta, best_score)
                        if beta <= alpha:
                            break

            return best_score

    def find_best_move(self, board, ai_player, human_player):
        """
        Find the best move for the AI using minimax
        Returns the row and column of the best move
        """
        self.ai_player = ai_player
        self.human_player = human_player

        best_val = -1000
        best_move = None

        # Try all possible moves and choose the best one
        for row in range(3):
            for col in range(3):
                if board[row][col] == "":
                    # Make the move
                    board[row][col] = self.ai_player

                    # Compute score for this move
                    move_val = self.minimax(board, 0, False, -1000, 1000)

                    # Undo the move
                    board[row][col] = ""

                    # If this move is better than the best move, update best move
                    if move_val > best_val:
                        best_val = move_val
                        best_move = (row, col)

        return best_move