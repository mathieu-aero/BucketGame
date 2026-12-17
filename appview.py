import tkinter as tk
from drawer import Drawer
from game import Game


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

        self._status_label = tk.Label(self._root,text="Start", bg="#1e272e", fg="#ecf0f1", font=("Arial", 13, "bold"))

        self._pick_buttons = []
        self._action_buttons = {}

        self._buttons_generation()

        self._pick_frame.pack()
        self._pick_actions.pack()
        self._status_label.place(relx=1.0, x=-20, y=15, anchor="ne")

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
        state="normal"
        if self._game.is_won():
            state = "disabled"

        selected_index = self._game.get_selected_index()
        for i, button in enumerate(self._pick_buttons):
            if i == selected_index:
                button.config(highlightbackground="#3498db", state=state)
            else:
                button.config(highlightbackground="#ecf0f1", state=state)

    def _update_action_buttons(self):
        if self._game.is_won():
            for button in self._action_buttons.values():
                button.config(state="disabled")
        else:
            buckets = self._game.get_bucket_list()
            selected_index = self._game.get_selected_index()
            selected_bucket = buckets[selected_index]

            if selected_bucket.get_water() == 0:
                self._action_buttons["Fill"].config(state="normal")
                self._action_buttons["Pour"].config(state="disabled")
                self._action_buttons["Empty"].config(state="disabled")
            elif selected_bucket.get_water() == selected_bucket.get_capacity():
                self._action_buttons["Fill"].config(state="disabled")
                self._action_buttons["Pour"].config(state="normal")
                self._action_buttons["Empty"].config(state="normal")
            else:
                self._action_buttons["Pour"].config(state="normal")
                self._action_buttons["Fill"].config(state="normal")
                self._action_buttons["Empty"].config(state="normal")

    def _get_water_levels(self):
        water_levels = []
        for bucket in self._game.get_bucket_list():
            water_levels.append(bucket.get_water())
        return water_levels

    def _assess_water_coordinates(self):
        water_levels = self._get_water_levels()
        water_coordinates = self._config.get_water_rectangle_coordinates(water_levels)
        return water_coordinates

    def _get_label_message(self):
        current = self._game.get_moves_made()
        if self._game.is_won():
            message = f"Victory in {current} attempts !"
        else:
            if current == 0:
                message = "Start"
            elif current == 1:
                message = "1st attempt"
            elif current == 2:
                message = "2nd attempt"
            elif current == 3:
                message = "3rd attempt"
            else:
                message = f"{current} attempt"
        return message

    def _update_label(self):
        message = self._get_label_message()
        color = "#2ecc71" if self._game.is_won() else "#ecf0f1"
        self._status_label.config(text=message, fg=color)

    def render(self):
        self._drawer.clear()
        self._drawer.draw_table(self._config.get_coordinates())
        self._drawer.draw_water(self._assess_water_coordinates())
        self._drawer.draw_bucket(self._config.get_bucket_rectangle_coordinates())
        self._drawer.draw_graduations(self._config.get_bucket_graduation())
        self._update_pick_button()
        self._update_action_buttons()
        self._update_label()
