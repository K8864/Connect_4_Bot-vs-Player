import pygame
import Connect4Engine
import Connect4AI
from GameState import GameState


class Connect4Game:
    engine: Connect4Engine
    ai: Connect4AI
    x_size = 700
    y_size = 600
    running = False
    screen = None

    def __init__(self, engine, ai):
        pygame.init()
        self.screen = pygame.display.set_mode((Connect4Game.x_size, Connect4Game.y_size), pygame.RESIZABLE)
        pygame.display.set_caption("Connect 4")
        self.font = pygame.font.SysFont(None, 64)
        self.small_font = pygame.font.SysFont(None, 40)
        self.running = True
        self.engine = engine
        self.ai = ai

        # game flow & player type settings (both default to Person)
        self.state = "MENU"
        self.p1_is_ai = False
        self.p2_is_ai = False

    def reset_game(self):
        for row in range(6):
            for col in range(7):
                self.engine.board[row][col] = '-'
        self.engine.set_turn(True)

    def get_menu_buttons(self):
        x_size, y_size = self.screen.get_size()
        btn_w, btn_h = 180, 55
        p1_btn = pygame.Rect(x_size // 2 + 40, y_size // 2 - 75, btn_w, btn_h)
        p2_btn = pygame.Rect(x_size // 2 + 40, y_size // 2 + 5, btn_w, btn_h)
        start_btn = pygame.Rect(x_size // 2 - 110, y_size // 2 + 105, 220, 60)
        return p1_btn, p2_btn, start_btn

    def get_play_again_button(self):
        x_size, y_size = self.screen.get_size()
        return pygame.Rect(x_size // 2 - 120, y_size // 2 + 50, 240, 60)

    def draw_button(self, rect, text, bg_color, text_color=(255, 255, 255)):
        pygame.draw.rect(self.screen, bg_color, rect, border_radius=8)
        pygame.draw.rect(self.screen, (0, 0, 0), rect, 2, border_radius=8)
        label = self.small_font.render(text, True, text_color)
        label_rect = label.get_rect(center=rect.center)
        self.screen.blit(label, label_rect)

    def draw_menu(self, p1_btn, p2_btn, start_btn):
        x_size, y_size = self.screen.get_size()
        self.screen.fill((240, 240, 245))
        title = self.font.render("Connect 4", True, (20, 20, 40))
        title_rect = title.get_rect(center=(x_size // 2, y_size // 2 - 170))
        self.screen.blit(title, title_rect)

        # player 1
        p1_label = self.small_font.render("Player 1 (Red):", True, (200, 30, 30))
        p1_label_rect = p1_label.get_rect(midright=(x_size // 2 + 20, p1_btn.centery))
        self.screen.blit(p1_label, p1_label_rect)
        self.draw_button(
            p1_btn,
            "AI" if self.p1_is_ai else "Person",
            (180, 90, 60) if self.p1_is_ai else (70, 130, 180),
        )

        # player 2
        p2_label = self.small_font.render("Player 2 (Yellow):", True, (180, 140, 0))
        p2_label_rect = p2_label.get_rect(midright=(x_size // 2 + 20, p2_btn.centery))
        self.screen.blit(p2_label, p2_label_rect)
        self.draw_button(
            p2_btn,
            "AI" if self.p2_is_ai else "Person",
            (180, 90, 60) if self.p2_is_ai else (70, 130, 180),
        )

        # start Game button
        self.draw_button(start_btn, "Start Game", (46, 160, 67))

    # draws the board on the screen, which is just a 7x6 grid of rectangles, with red for player 1, yellow for player 2, and white for unclaimed
    def draw_board(self):
        x_size, y_size = self.screen.get_size()
        self.screen.fill((255, 255, 255))
        for row in range(6):
            for col in range(7):
                color = (255, 0, 0) if self.engine.board[row][col] == 'x' else (255, 255, 0) if self.engine.board[row][col] == 'o' else (255, 255, 255)
                pygame.draw.rect(self.screen, color, (col * (x_size // 7), row * (y_size // 6), x_size // 7, y_size // 6))
                pygame.draw.rect(self.screen, (0, 0, 0), (col * (x_size // 7), row * (y_size // 6), x_size // 7, y_size // 6), 1)

    def draw_game_over(self, winner, play_again_btn):
        x_size, y_size = self.screen.get_size()

        # darken the board with a semi-transparent overlay
        overlay = pygame.Surface((x_size, y_size), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))

        # draw centered win/draw text
        message = f"Player {winner.upper()} wins" if winner != '-' else "It's a Draw!"
        win_text = self.font.render(message, True, (255, 255, 255))
        text_rect = win_text.get_rect(center=(x_size // 2, y_size // 2 - 20))
        self.screen.blit(win_text, text_rect)

        # draw Play Again button
        self.draw_button(play_again_btn, "Play Again", (46, 160, 67))

    def is_board_full(self):
        return all(self.engine.board[0][col] != '-' for col in range(7))

    def is_current_player_ai(self):
        current_turn = self.engine.get_turn()
        return (current_turn and self.p1_is_ai) or (not current_turn and self.p2_is_ai)

    def play_ai_turn(self):
        current_turn = self.engine.get_turn()
        self.ai.player_bool = current_turn
        current_state = GameState([row[:] for row in self.engine.board], current_turn)
        _, column = self.ai.minimax(current_state, self.ai.depth, current_turn)
        if column is not None:
            try:
                self.engine.playTurn(current_turn, column)
            except ValueError as e:
                print(e)

    def run(self):
        while self.running:
            if self.state == "MENU":
                p1_btn, p2_btn, start_btn = self.get_menu_buttons()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if p1_btn.collidepoint(event.pos):
                            self.p1_is_ai = not self.p1_is_ai
                        elif p2_btn.collidepoint(event.pos):
                            self.p2_is_ai = not self.p2_is_ai
                        elif start_btn.collidepoint(event.pos):
                            self.reset_game()
                            self.state = "PLAYING"

                self.draw_menu(p1_btn, p2_btn, start_btn)
                pygame.display.flip()

            elif self.state == "PLAYING":
                winner = self.engine.checkWin()
                game_over = winner != '-' or self.is_board_full()
                play_again_btn = self.get_play_again_button()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if game_over and play_again_btn.collidepoint(event.pos):
                            self.reset_game()
                            self.state = "MENU"
                        elif not game_over and not self.is_current_player_ai():
                            mouse_x, mouse_y = pygame.mouse.get_pos()
                            x_size, _ = self.screen.get_size()
                            column = mouse_x // (x_size // 7)
                            try:
                                self.engine.playTurn(self.engine.get_turn(), column)
                            except ValueError as e:
                                print(e)

                if self.state != "PLAYING":
                    continue

                self.draw_board()

                winner = self.engine.checkWin()
                game_over = winner != '-' or self.is_board_full()
                if game_over:
                    self.draw_game_over(winner, play_again_btn)

                pygame.display.flip()

                # let the updated board render first, then run the AI move if it's an AI's turn
                if not game_over and self.is_current_player_ai():
                    self.play_ai_turn()