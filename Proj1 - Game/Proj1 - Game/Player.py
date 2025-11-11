import tkinter as tk
from tkinter import messagebox


class Player:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Game Setup")
        self.window.resizable(False, False)

        # Set window colors
        bg_color = "#343434"
        fg_color = "white"

        self.window.configure(bg=bg_color)

        # Create a frame
        self.frame = tk.Frame(self.window, bg=bg_color, padx=20, pady=20)
        self.frame.pack()

        # Header label
        self.label = tk.Label(self.frame,
                              text="Game Setup",
                              font=("Consolas", 18, "bold"),
                              bg=bg_color,
                              fg=fg_color)
        self.label.grid(row=0, column=0, columnspan=2, pady=10)

        # Variables to store selections
        self.player_symbol = tk.StringVar(value="X")  # Default to X
        self.first_move = tk.StringVar(value="Human")  # Default to Human starts first

        self.algoType = tk.StringVar(value="min_max")  # Set default value

        # Step 1: Choose your symbol
        tk.Label(self.frame, text="1. Choose your symbol:", font=("Consolas", 14),
                 bg=bg_color, fg=fg_color).grid(row=1, column=0, columnspan=2, sticky="w", pady=(15, 5))

        # Radio buttons for X or O
        self.x_radio = tk.Radiobutton(self.frame, text="X", font=("Consolas", 14),
                                      variable=self.player_symbol, value="X",
                                      bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.x_radio.grid(row=2, column=0, sticky="w", padx=(20, 0), pady=5)

        self.o_radio = tk.Radiobutton(self.frame, text="O", font=("Consolas", 14),
                                      variable=self.player_symbol, value="O",
                                      bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.o_radio.grid(row=2, column=1, sticky="w", pady=5)

        # Step 2: Choose who starts first
        tk.Label(self.frame, text="2. Who starts first?", font=("Consolas", 14),
                 bg=bg_color, fg=fg_color).grid(row=3, column=0, columnspan=2, sticky="w", pady=(15, 5))

        # Radio buttons for who starts first
        self.human_radio = tk.Radiobutton(self.frame, text="You", font=("Consolas", 14),
                                          variable=self.first_move, value="Human",
                                          bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.human_radio.grid(row=4, column=0, sticky="w", padx=(20, 0), pady=5)

        self.ai_radio = tk.Radiobutton(self.frame, text="AI", font=("Consolas", 14),
                                       variable=self.first_move, value="AI",
                                       bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.ai_radio.grid(row=4, column=1, sticky="w", pady=5)

        # Step 3: Choose algorithm type
        tk.Label(self.frame, text="3. Choose algorithm:", font=("Consolas", 14),
                 bg=bg_color, fg=fg_color).grid(row=5, column=0, columnspan=2, sticky="w", pady=(15, 5))

        # Radio buttons for algorithm type
        self.minmax = tk.Radiobutton(self.frame, text="Min Max", font=("Consolas", 14),
                                     variable=self.algoType, value="min_max",
                                     bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.minmax.grid(row=6, column=0, sticky="w", padx=(20, 0), pady=5)

        self.alphabeta = tk.Radiobutton(self.frame, text="Alpha Beta", font=("Consolas", 14),
                                        variable=self.algoType, value="alpha_beta",
                                        bg=bg_color, fg=fg_color, selectcolor=bg_color)
        self.alphabeta.grid(row=6, column=1, sticky="w", pady=5)

        # Start Game button
        self.btn_StartGame = tk.Button(self.frame, text="Start Game",
                                       font=("Consolas", 14, "bold"),
                                       bg="#4584b6", fg="white",
                                       width=12, height=1,
                                       command=self.start_game)
        self.btn_StartGame.grid(row=7, column=0, columnspan=2, pady=20)

        # Center the window
        self.center_window(420, 480)  # Increased height to accommodate new controls

        self.window.mainloop()

    def center_window(self, width, height):
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.window.geometry(f"{width}x{height}+{x}+{y}")

    def start_game(self):
        try:
            # Get selected symbol for human player
            human_symbol = self.player_symbol.get()
            ai_symbol = "O" if human_symbol == "X" else "X"

            # Get who starts first
            first_player = self.first_move.get()  # "Human" or "AI"

            # Determine the symbol of the starting player
            if first_player == "Human":
                starting_player = human_symbol  # Human starts with their chosen symbol
                ai_first = "0"  # AI doesn't go first
            else:  # AI starts
                starting_player = ai_symbol  # AI starts with their symbol
                ai_first = "1"  # AI goes first

            # Pass appropriate parameters to the game
            self.window.destroy()

            if self.algoType.get() == "min_max":
                import TicTacToe as ttt
                game = ttt.TicTacToe(starting_player, ai_first, "0", 1)
                game.run()
            elif self.algoType.get() == "alpha_beta":
                import TicTacToe as ttab
                game = ttab.TicTacToe(starting_player, ai_first, "0", 0)
                game.run()
        except Exception as e:
            messagebox.showwarning("Error", str(e))


# Run Player selection when the script is executed
if __name__ == "__main__":
    Player()