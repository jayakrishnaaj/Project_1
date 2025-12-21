import random

class AIPlayer:
    def __init__(self, difficulty='random'):
        self.difficulty = difficulty
    
    def get_move(self, game):
        if self.difficulty == 'random':
            return self.random_move(game)
        elif self.difficulty == 'smart':
            return self.smart_move(game)
    
    def random_move(self, game):
        return random.choice(game.available_moves())
    
    def smart_move(self, game):
        # 1. Check if AI can win
        for move in game.available_moves():
            game.board[move] = 'O'
            if game.check_winner() == 'O':
                game.board[move] = ' '
                return move
            game.board[move] = ' '
        
        # 2. Block player from winning
        for move in game.available_moves():
            game.board[move] = 'X'
            if game.check_winner() == 'X':
                game.board[move] = ' '
                return move
            game.board[move] = ' '
        
        # 3. Take center if available
        if 4 in game.available_moves():
            return 4
        
        # 4. Take a corner
        corners = [0, 2, 6, 8]
        available_corners = [c for c in corners if c in game.available_moves()]
        if available_corners:
            return random.choice(available_corners)
        
        # 5. Take any remaining move
        return random.choice(game.available_moves())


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


# Functions are OUTSIDE the class - no indentation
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
            return
        
        game.switch_player()
    
    # If we get here, it's a tie
    game.print_board()
    print("It's a tie!")


def play_vs_ai(difficulty='smart'):
    game = TicTacToe()
    ai = AIPlayer(difficulty)
    
    print(f"You are X, AI is O (Difficulty: {difficulty})")
    
    while not game.game_over():
        game.print_board()
        
        if game.current_player == 'X':
            # Human turn
            while True:
                try:
                    move = int(input("Your move (0-8): "))
                    if move in game.available_moves():
                        game.make_move(move)
                        break
                    else:
                        print("Invalid move!")
                except ValueError:
                    print("Enter a number!")
        else:
            # AI turn
            print("AI is thinking...")
            move = ai.get_move(game)
            game.make_move(move)
            print(f"AI chose position {move}")
        
        # Check winner
        winner = game.check_winner()
        if winner:
            game.print_board()
            if winner == 'X':
                print("🎉 You win!")
            else:
                print("🤖 AI wins!")
            return
        
        game.switch_player()
    
    game.print_board()
    print("It's a tie!")


# Run the game
if __name__ == "__main__":
    while True:
        print("\n=== TIC-TAC-TOE ===")
        print("1. Play vs Human")
        print("2. Play vs AI (Random)")
        print("3. Play vs AI (Smart)")
        print("4. Quit")
        
        choice = input("Choose option: ")
        
        if choice == '1':
            play_human_vs_human()
        elif choice == '2':
            play_vs_ai('random')
        elif choice == '3':
            play_vs_ai('smart')
        elif choic1e == '4':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice!")