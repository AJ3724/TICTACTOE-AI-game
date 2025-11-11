import tkinter as tk
import tkinter.messagebox as msg
import Logg as log


class TicTacToe:
    def __init__(self, chosenPlayer, ai, real, type):
        self.winner1 = 0  # X wins
        self.winner2 = 0  # O wins
        self.playerX = "X"
        self.playerO = "O"
        self.ai = "minmax"

        if type == 1:
            self.ai_type = "minmax"
        elif type == 0:
            self.ai_type = "alphabeta"

        # Determine which symbol belongs to human and AI based on the chosen player
        # and who goes first (ai or human)
        if ai == "1":  # AI goes first
            self.aiPlayer = chosenPlayer  # AI gets the chosen symbol
            self.realPlayer = "O" if chosenPlayer == "X" else "X"  # Human gets the other symbol
        else:  # Human goes first
            self.realPlayer = chosenPlayer  # Human gets the chosen symbol
            self.aiPlayer = "O" if chosenPlayer == "X" else "X"  # AI gets the other symbol

        # Set the current player to whoever starts first
        self.curr_player = chosenPlayer

        # This is always an AI game
        self.is_ai_game = True

        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.turns = 0
        self.game_over = False

        # Colors
        self.color_blue = "#4584b6"
        self.color_yellow = "#ffde57"
        self.color_gray = "#343434"
        self.color_light_gray = "#646464"

        # Setup window
        self.window = tk.Tk()
        self.window.title("Tic Tac Toe")
        self.window.configure(bg=self.color_gray)
        self.window.resizable(False, False)

        # Create main frame
        self.frame = tk.Frame(self.window, bg=self.color_gray, padx=10, pady=10)
        self.frame.pack()

        # Player turn label
        self.label = tk.Label(self.frame, text=f"{self.curr_player}'s Turn",
                              font=("Consolas", 14, "bold"),
                              background=self.color_gray,
                              foreground="white")
        self.label.grid(row=0, column=0, columnspan=3, pady=5)

        # Display who is who
        self.player_info = tk.Label(self.frame,
                                    text=f"You: {self.realPlayer}    AI: {self.aiPlayer}",
                                    font=("Consolas", 12),
                                    background=self.color_gray,
                                    foreground=self.color_yellow)
        self.player_info.grid(row=1, column=0, columnspan=3, pady=5)

        # Create 3x3 board buttons
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        for row in range(3):
            for col in range(3):
                self.buttons[row][col] = tk.Button(self.frame, text="",
                                                   font=("Consolas", 24, "bold"),
                                                   background=self.color_light_gray,
                                                   foreground=self.color_blue,
                                                   width=4, height=1,
                                                   command=lambda r=row, c=col: self.set_tile(r, c))
                self.buttons[row][col].grid(row=row + 2, column=col, padx=3, pady=3)

        # Scoreboard Labels
        self.score_x_label = tk.Label(self.frame, text=f"X Wins: {self.winner1}",
                                      font=("Consolas", 12),
                                      background=self.color_gray,
                                      foreground="white")
        self.score_x_label.grid(row=5, column=0, pady=5)

        self.score_o_label = tk.Label(self.frame, text=f"O Wins: {self.winner2}",
                                      font=("Consolas", 12),
                                      background=self.color_gray,
                                      foreground="white")
        self.score_o_label.grid(row=5, column=2, pady=5)

        # Restart button
        self.restart_button = tk.Button(self.frame, text="Restart",
                                        font=("Consolas", 12),
                                        background=self.color_blue,
                                        foreground="white",
                                        width=8, height=1,
                                        command=self.new_game)
        self.restart_button.grid(row=6, column=0, pady=10)

        # Change Player Button
        self.change_player_button = tk.Button(self.frame, text="Change",
                                              font=("Consolas", 12),
                                              background=self.color_yellow,
                                              foreground="black",
                                              width=8, height=1,
                                              command=self.change_player)
        self.change_player_button.grid(row=6, column=2, pady=10)

        # Center window
        self.center_window(300, 400)

        # If AI starts first, make its move with a delay
        if self.curr_player == self.aiPlayer:
            self.window.after(500, self.ai_move)

    def center_window(self, width, height):
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def set_tile(self, row, col):
        # Prevent move if game is over or tile is already occupied
        if self.game_over or self.board[row][col] != "":
            return

        # If it's AI's turn, do nothing (prevent clicking during AI turn)
        if self.curr_player == self.aiPlayer:
            return

        # Human player's move
        self.board[row][col] = self.curr_player
        self.buttons[row][col].config(text=self.curr_player)

        # Check for winner or tie
        self.check_winner()

        # If game is not over, switch players
        if not self.game_over:
            # Switch players
            self.curr_player = self.playerO if self.curr_player == self.playerX else self.playerX
            self.label["text"] = f"{self.curr_player}'s Turn"

            # If it's AI's turn, make AI move with a delay
            if self.curr_player == self.aiPlayer:
                self.window.after(500, self.ai_move)

    def ai_move(self):
        # Prevent AI move if game is over
        if self.game_over:
            return

        # Create an instance of Logg
        logger = log.Logg()

        # Get best move based on algorithm type
        if self.ai_type == "alphabeta":
            # The logger will use the AlphaBeta algorithm
            best_move = logger.best_move(self.board, self.aiPlayer, self.realPlayer)
        else:  # minmax
            # The logger will use the MinMax algorithm
            best_move = logger.best_move(self.board, self.aiPlayer, self.realPlayer)

        # Optional: Print the computation log
        logger.print_log()

        # Validate move
        if best_move is None:
            print("No valid move found!")
            return

        row, col = best_move

        # Additional check to prevent overwriting occupied tiles
        if self.board[row][col] == "":
            # Make AI's move
            self.board[row][col] = self.curr_player
            self.buttons[row][col].config(text=self.curr_player)

            # Check for winner or tie
            self.check_winner()

            # If game is not over, switch to human player
            if not self.game_over:
                self.curr_player = self.playerO if self.curr_player == self.playerX else self.playerX
                self.label["text"] = f"{self.curr_player}'s Turn"
        else:
            print(f"Error: Attempted to place AI move in occupied space at {row}, {col}")

    def check_winner(self):
        self.turns += 1

        # Check rows, columns, and diagonals
        for i in range(3):
            # Check rows
            if self.board[i][0] == self.board[i][1] == self.board[i][2] != "":
                self.update_winner(self.board[i][0])
                return
            # Check columns
            if self.board[0][i] == self.board[1][i] == self.board[2][i] != "":
                self.update_winner(self.board[0][i])
                return

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] != "":
            self.update_winner(self.board[0][0])
            return

        if self.board[0][2] == self.board[1][1] == self.board[2][0] != "":
            self.update_winner(self.board[0][2])
            return

        # Check for tie
        if self.turns == 9:
            self.label.config(text="Tie!", foreground=self.color_yellow)
            self.game_over = True

    def update_winner(self, player):
        self.label.config(text=f"{player} Wins!", foreground="yellow", font=("Consolas", 16, "bold"))
        self.game_over = True

        # Update win count
        if player == "X":
            self.winner1 += 1
        elif player == "O":
            self.winner2 += 1

        # Update scoreboard labels
        self.score_x_label.config(text=f"X Wins: {self.winner1}")
        self.score_o_label.config(text=f"O Wins: {self.winner2}")

        # Show winner message with info about who won (AI or human)
        winner_text = "AI wins!" if player == self.aiPlayer else "You win!"
        msg.showinfo("Game Over", winner_text)

    def new_game(self):
        # Reset game state
        self.turns = 0
        self.game_over = False
        self.label.config(text=f"{self.curr_player}'s Turn", foreground="white")

        # Clear board
        for row in range(3):
            for col in range(3):
                self.board[row][col] = ""
                self.buttons[row][col].config(text="", foreground=self.color_blue, background=self.color_light_gray)

        # If AI starts, make its move
        if self.curr_player == self.aiPlayer:
            self.window.after(500, self.ai_move)

    def change_player(self):
        self.window.destroy()
        # Import here to avoid circular imports
        import Player as p
        p.Player()

    def run(self):
        self.window.mainloop()