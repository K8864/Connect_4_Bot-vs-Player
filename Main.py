import Connect4Engine
import Connect4GameUI
import Connect4AI

def main():
    engine = Connect4Engine()
    ai = Connect4AI(False, 1, engine)  # AI plays as player 2 (False), depth 1
    game = Connect4GameUI(engine, ai)
    game.run()

if __name__ == "__main__":
    main()