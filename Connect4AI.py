from GameState import GameState


class Connect4AI:
    LOOKUP = (
        0, 1, 10, 100, 100000,   # 0, 1, 2, 3, 4
        -1, 0, 0, 0, 0,          # 5, 6, 7, 8, 9
        -10, 0, 0, 0, 0,         # 10, 11, 12, 13, 14
        -100, 0, 0, 0, 0,        # 15, 16, 17, 18, 19
        -100000                  # 20
    )

    def __init__(self, player_bool, depth, engine):
        self.engine = engine # needs the game engine to access the board and turn
        self.player_bool = player_bool # True for player 1 ('x'), False for player 2 ('o')
        self.depth = depth # aka difficulty
        self.windows = []
        for i in range(42):
            if i % 7 < 4:
                self.windows.append((i, i + 1, i + 2, i + 3)) # horizontal
                if i < 18:
                    self.windows.append((i, i + 8, i + 16, i + 24)) # diagonal \
            if i < 21:
                self.windows.append((i, i + 7, i + 14, i + 21)) # vertical
                if i % 7 > 2:
                    self.windows.append((i, i + 6, i + 12, i + 18)) # diagonal /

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
        encoded = []
        for i in range(6):
            for j in range(7):
                if state.board[i][j] == 'x':
                    encoded.append(1)
                elif state.board[i][j] == 'o':
                    encoded.append(5)
                else:
                    encoded.append(0)
        return encoded

    # this is much faster than the engine's check win, which should make the AI faster
    def check_win(self, encoded_board):
        for a, b, c, d in self.windows:
            window_sum = encoded_board[a] + encoded_board[b] + encoded_board[c] + encoded_board[d]
            if window_sum == 4:
                return 'x'
            elif window_sum == 20:
                return 'o'
        return '-'

    # cleaner (and faster) than previous version
    def calc_score(self, encoded_board):
        position_score = 0
        lookup = self.LOOKUP
        for a, b, c, d in self.windows:
            position_score += lookup[
                encoded_board[a] + encoded_board[b] + encoded_board[c] + encoded_board[d]
            ]
        return position_score
    

    # Minimax algorithm with alpha-beta pruning
    def minimax(self, state, depth, maximizing_player, alpha=float('-inf'), beta=float('inf')):
        encoded_board = self.encode_board(state)
        winner = self.check_win(encoded_board)
        if winner == 'x':
            return 100000 + depth, None
        elif winner == 'o':
            return -100000 - depth, None

        raw_moves = state.get_valid_moves()
        if not raw_moves:
            return 0, None
        if depth == 0:
            return self.calc_score(encoded_board), None

        # order columns from center to edge for stronger alpha-beta cutoffs
        valid_moves = [col for col in (3, 2, 4, 1, 5, 0, 6) if col in raw_moves]

        if maximizing_player:
            max_eval = float('-inf')
            best_move = valid_moves[0]
            for col in valid_moves:
                new_board = [row[:] for row in state.board]
                for row in range(5, -1, -1):
                    if new_board[row][col] == '-':
                        new_board[row][col] = 'x'
                        break
                score, _ = self.minimax(
                    GameState(new_board, not state.turn_bool),
                    depth - 1,
                    False,
                    alpha,
                    beta,
                )
                if score > max_eval:
                    max_eval = score
                    best_move = col
                alpha = max(alpha, max_eval)
                if beta <= alpha:
                    break
            return max_eval, best_move
        else:
            min_eval = float('inf')
            best_move = valid_moves[0]
            for col in valid_moves:
                new_board = [row[:] for row in state.board]
                for row in range(5, -1, -1):
                    if new_board[row][col] == '-':
                        new_board[row][col] = 'o'
                        break
                score, _ = self.minimax(
                    GameState(new_board, not state.turn_bool),
                    depth - 1,
                    True,
                    alpha,
                    beta,
                )
                if score < min_eval:
                    min_eval = score
                    best_move = col
                beta = min(beta, min_eval)
                if beta <= alpha:
                    break
            return min_eval, best_move