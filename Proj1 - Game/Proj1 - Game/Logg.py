class Logg:
    def __init__(self):
        self.log_entries = []
        self.minimax = None
        self.alpha_beta = None

    def log(self, message):
        """Add a log message"""
        self.log_entries.append(message)

    def print_log(self):
        """Print all log entries"""
        for entry in self.log_entries:
            print(entry)

    def best_move(self, board, ai_player, human_player):
        """Wrapper for finding best move with logging"""
        from MinMax import MinMax
        from AlphaBeta import AlphaBeta

        self.log(f"Finding best move for AI player '{ai_player}' against human player '{human_player}'")

        # Current board state logging
        self.log("Current board state:")
        for row in board:
            self.log(" ".join([cell if cell else "·" for cell in row]))

        # Get the AI type from TicTacToe
        import inspect
        frame = inspect.currentframe()
        frame_info = inspect.getouterframes(frame)

        ai_type = "minmax"  # Default
        for frame_data in frame_info:
            frame_locals = frame_data.frame.f_locals
            if 'self' in frame_locals and hasattr(frame_locals['self'], 'ai_type'):
                ai_type = frame_locals['self'].ai_type
                break

        # Find best move based on algorithm type
        best_move = None
        if ai_type == "alphabeta":
            self.log("Using Alpha-Beta pruning algorithm")
            if self.alpha_beta is None:
                self.alpha_beta = AlphaBeta()
                self.alpha_beta.set_logger(self)
            best_move = self.alpha_beta.find_best_move(board, ai_player, human_player)
        else:
            self.log("Using MinMax algorithm")
            if self.minimax is None:
                self.minimax = MinMax()
            best_move = self.minimax.find_best_move(board, ai_player, human_player)

        if best_move:
            row, col = best_move
            self.log(f"Best move found: ({row}, {col})")
        else:
            self.log("No valid move found")

        return best_move