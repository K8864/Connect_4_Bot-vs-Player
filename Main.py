from Connect4Engine import Connect4Engine
from Connect4GameUI import Connect4Game
from Connect4AI import Connect4AI

def main():
    engine = Connect4Engine()
    ai = Connect4AI(False, 8, engine) # depth of 8 makes the AI's thinking time seem more human
    game = Connect4Game(engine, ai)
    game.run()

if __name__ == "__main__":
    main()