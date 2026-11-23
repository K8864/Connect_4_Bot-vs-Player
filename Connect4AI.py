class Connect4AI:
    score = 0
    windows = [] # contains tuples of the indicies of all 4-in-a-row windows, used for scoring
    def __init__(self, player_bool, depth,engine):
        self.engine = engine # needs the game engine to access the board and turn
        self.player_bool = player_bool # True for player 1, False for player 2
        self.depth = depth # aka difficulty
        for i in range (41):
            if i%7 < 4:
                self.windows.append((i, i+1, i+2, i+3)) # horizontal
                if i < 18:
                    self.windows.append((i, i+8, i+16, i+24)) # diagonal \
            if i<21:
                self.windows.append((i, i+7, i+14, i+21)) # vertical
                if i%7 > 2:
                    self.windows.append((i, i+6, i+12, i+18)) # diagonal /

    def minimax(self, state, depth, maximizing_player):
        winner = self.engine.checkWin()
        if winner == 'x':
            return 1
        elif winner == 'o':
            return -1
        elif depth == 0 or not state.get_valid_moves():
            return 0

        if maximizing_player:
            max_eval = float('-inf')
            for next_state in state.get_next_state():
                eval = self.minimax(next_state, depth - 1, False)
                max_eval = max(max_eval, eval)
            return max_eval
        else:
            min_eval = float('inf')
            for next_state in state.get_next_state():
                eval = self.minimax(next_state, depth - 1, True)
                min_eval = min(min_eval, eval)
            return min_eval
        
    
        
    """
    There are only 69 possible 4-in-a-row window and 42 squares.
    An x is represented by a +1, o is +5, and empty spaces are 0.
    Every 4-window will be tallied with the values above, and only 1, 2, 3, 5, 10, 15 mean there is a threat.
    The tally will automatically handle single vs double ended threats (since double counts as two single threats, eg. -xxx and xxx-)
    The tally will automatically handle closed threats (eg xxx-  ->  xxxo, tally will become not 16, and that adds 0 score)
    Sums of the 4-window will be checked in a lookup table, with 1,2,3 adding 1, 10, and 100 score respectively, and 5, 10, 15 adding -1, -10, and -100 score respectively.
    This will also automatically encourage playing in the middle, since the middle squares have the most open 4-windows, and so the score will be higher for middle squares.
    """
    def encode_board(self, state):
        ...