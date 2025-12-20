class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]  
        self.current_player = 'X'
    
    def print_board(self):
        print(f"\n {self.board[0]} | {self.board[1]} | {self.board[2]} ")
        print("---|---|---")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]} ")
        print("---|---|---")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]} ")
        print()
    
    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']
    
    def make_move(self, position):
        if self.board[position] == ' ':
            self.board[position] = self.current_player
            return True
        return False
    
    def switch_player(self):
        self.current_player = 'O' if self.current_player == 'X' else 'X'
    
    def check_winner(self):
        # All winning combinations
        win_patterns = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        
        for pattern in win_patterns:
            if (self.board[pattern[0]] == self.board[pattern[1]] == 
                self.board[pattern[2]] != ' '):
                return self.board[pattern[0]]  # Return 'X' or 'O'
        
        return None  # No winner yet
    
    def is_board_full(self):
        return ' ' not in self.board
    
    def game_over(self):
        return self.check_winner() is not None or self.is_board_full()


# This function is OUTSIDE the class - no indentation
def play_human_vs_human():
    game = TicTacToe()
    
    while not game.game_over():
        game.print_board()
        print(f"Player {game.current_player}'s turn")
        
        # Get valid move from player
        while True:
            try:
                move = int(input("Enter position (0-8): "))
                if move in game.available_moves():
                    game.make_move(move)
                    break
                else:
                    print("Invalid move! Try again.")
            except ValueError:
                print("Please enter a number!")
        
        # Check for winner
        winner = game.check_winner()
        if winner:
            game.print_board()
            print(f"🎉 Player {winner} wins!")
            return  # Fixed indentation here
        
        game.switch_player()
    
    # If we get here, it's a tie
    game.print_board()
    print("It's a tie!")


# Run the game
if __name__ == "__main__":
    play_human_vs_human()