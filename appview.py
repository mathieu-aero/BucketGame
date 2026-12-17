import tkinter as tk
from drawer import Drawer

class AppView:
    def __init__(self, root, config, game):
        self._root = root
        self._config = config
        self._game = game

        w = self._config.get_window_width()
        h = self._config.get_canvas_height()

        self._canvas = tk.Canvas(self._root, width=w, height=h, bg="#1e272e", highlightthickness=0)
        self._canvas.pack()

        self._drawer = Drawer(self._canvas)

        self._controls_frame = tk.Frame(self._root, bg="#2c3e50")
        self._controls_frame.pack(fill="both", expand=True)

        self._pick_frame = tk.Frame(self._controls_frame, bg="#2c3e50", padx=10, pady=10)

        self._pick_actions = tk.Frame(self._controls_frame, bg="#2c3e50", padx=10, pady=10)

        self._pick_buttons = []
        self._action_buttons = {}

        self._buttons_generation()

        self._pick_frame.pack()
        self._pick_actions.pack()

    def _buttons_generation(self):
        buckets = self._game.get_bucket_list()
        for i, bucket in enumerate(buckets):
            bucket_name = bucket.get_name()

            bucket_button = tk.Button(
                self._pick_frame,
                text=f"Pick {bucket_name}",
                command=lambda idx=i: self._on_select(idx)
            )
            bucket_button.pack(side="left", padx=10, pady=10)
            self._pick_buttons.append(bucket_button)

        for label, action_method in self._game.get_actions().items():
            button = tk.Button(self._pick_actions, text=label)
            button.config(command=lambda m=action_method, b=button: self._on_action(m, b))
            button.pack(side="left", padx=10, pady=10)
            self._action_buttons[label] = button

    def _on_action(self, action_method, clicked_button):
        action_method()
        for btn in self._action_buttons.values():
            btn.config(highlightbackground="#ecf0f1")
        clicked_button.config(highlightbackground="#3498db")
        self.render()

    def _on_select(self, index):
            self._game.handle_bucket_click(index)
            self.render()

    def _update_pick_button(self):
        selected_index = self._game.get_selected_index()
        for i, button in enumerate(self._pick_buttons):
            if i == selected_index:
                button.config(highlightbackground = "#3498db")
            else:
                button.config(highlightbackground="#ecf0f1")

    def _update_action_buttons(self):
        buckets = self._game.get_bucket_list()
        selected_index = self._game.get_selected_index()
        selected_bucket = buckets[selected_index]

        if selected_bucket.get_water() == 0:
            self._action_buttons["Pour"].config(state="disabled")
            self._action_buttons["Empty"].config(state="disabled")
        else:
            self._action_buttons["Pour"].config(state="normal")
            self._action_buttons["Empty"].config(state="normal")

    def render(self):
        self._drawer.draw_table(self._config.get_coordinates())
        self._drawer.draw_bucket(self._config.get_bucket_rectangle_coordinates())
        self._drawer.draw_graduations(self._config.get_bucket_graduation())
        self._update_pick_button()
        self._update_action_buttons()
