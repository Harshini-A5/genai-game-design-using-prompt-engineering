
def create_board():
    """Create a 3x3 tic-tac-toe board with all empty spaces."""
    return [[' ' for _ in range(3)] for _ in range(3)]

board = create_board()

def get_player_input():
    """Get player symbols - player 1 chooses X or O, player 2 gets the other."""
    while True:
        player1_choice = input("Player 1, choose your symbol (X or O): ").upper()
        if player1_choice in ['X', 'O']:
            player2_choice = 'O' if player1_choice == 'X' else 'X'
            print(f"Player 1: {player1_choice}")
            print(f"Player 2: {player2_choice}")
            return player1_choice, player2_choice
        else:
            print("Invalid choice! Please enter 'X' or 'O'.")

def display_board(board):
        """Display the tic-tac-toe board in a formatted way."""
        for i, row in enumerate(board):
            print(' | '.join(row))
            if i < 2:
                print('---------')

    display_board(board)