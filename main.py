import tkinter as tk
from config import Config
from appview import AppView
from game import Game
from config import Config
from game import Game
from appview import AppView


def main():
    root = tk.Tk()
    config = Config(root)
    game = Game(config)
    app = AppView(root, config, game)

    app.render()

    root.mainloop()


if __name__ == "__main__":
    main()






