class Connect4Engine: 
    def __init__(self):
        self.board = [['-' for _ in range(7)] for _ in range(6)] # 6 rows, 7 columns
        # player 1 uses x, player 2 uses o, - means not claimed
        self.player_bool = True # player 1 is true, player 2 is false.

    def get_turn(self):
        return self.player_bool
    
    def set_turn(self, player):
        self.player_bool = player

    # plays a turn for player, returns the board after the turn if successful, raises ValueError if not
    def playTurn(self, player, column):
        if(player != self.player_bool):
            print("It's not your turn!")
            raise ValueError
        if(column < 0 or column > 6):
            print("Invalid column!")
            raise ValueError
        if(self.checkWin() != '-'):
            print("Game is already won by " + self.checkWin() + "!")
            raise ValueError
        for i in range(5, -1, -1):
            if(self.board[i][column] == '-'):
                self.board[i][column] = 'x' if player else 'o'
                self.player_bool = not self.player_bool # switches the player
                return self.board
        raise ValueError
    
    # checks to see if any player has won
    def checkWin(self):
        for i in range(6):
            for j in range(7):
                if(self.board[i][j] != '-'):
                    if(j < 4 and self.board[i][j] == self.board[i][j+1] == self.board[i][j+2] == self.board[i][j+3]): # horizontal 
                        return self.board[i][j]
                    if(i < 3 and self.board[i][j] == self.board[i+1][j] == self.board[i+2][j] == self.board[i+3][j]): # vertical
                        return self.board[i][j]
                    if(i < 3 and j < 4 and self.board[i][j] == self.board[i+1][j+1] == self.board[i+2][j+2] == self.board[i+3][j+3]): # diagonal \
                        return self.board[i][j]
                    if(i < 3 and j > 2 and self.board[i][j] == self.board[i+1][j-1] == self.board[i+2][j-2] == self.board[i+3][j-3]): # diagonal /
                        return self.board[i][j]
        return '-'