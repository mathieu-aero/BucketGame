import tkinter as tk
from config import Config
from appview import AppView
from game import Game

if __name__ == "__main__":
    root = tk.Tk()
    config = Config(root)
    game = Game(config)
    app = AppView(root, config, game)

    app.render()

    root.mainloop()
