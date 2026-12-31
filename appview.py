import tkinter as tk
from drawer import Drawer


class AppView:
    def __init__(self, root, config, game):
        self._root = root
        self._config = config
        self._game = game
        self._colors = self._config.get_colors()

        w = self._config.get_window_width()
        h = self._config.get_canvas_height()

        self._canvas = tk.Canvas(
            self._root, width=w,
            height=h,
            bg="#1e272e",
            highlightthickness=0)

        self._canvas.pack()

        self._drawer = Drawer(self._canvas, self._config.get_colors())

        self._controls_frame = tk.Frame(self._root, bg=self._colors["controls_bg"])
        self._controls_frame.pack(fill="both", expand=True)

        self._pick_frame = tk.Frame(self._controls_frame, bg=self._colors["controls_bg"], height=55)
        self._pick_frame.pack(side="top", fill='x', pady=(10, 5))

        self._pick_actions = tk.Frame(self._controls_frame, bg=self._colors["controls_bg"])
        self._pick_actions.pack(side="top", pady=(5, 12))

        self._status_label = tk.Label(
            self._root,
            text="Start",
            bg=self._colors["canvas_bg"],
            fg=self._colors["text_light"],
            font=("Arial", 14, "bold")
        )

        self._pick_buttons = []
        self._action_buttons = {}

        self._buttons_generation()

        self._status_label.place(relx=1.0, x=-20, y=15, anchor="ne")


    def _buttons_generation(self):
        action_style = self._config.get_action_btn_style()
        pick_style = self._config.get_pick_btn_style()
        action_configs = self._config.get_action_configs()

        buckets = self._game.get_bucket_list()
        bucket_x_positions = self._config.get_bucket_x_position()

        for i, (bucket, x_pos) in enumerate(zip(buckets, bucket_x_positions)):
            bucket_button = tk.Button(
                self._pick_frame,
                text=f"Pick {bucket.get_name()}",
                command=lambda idx=i: self._on_select(idx),
                **pick_style
            )
            bucket_button.place(x=x_pos, rely=0.5, anchor="center")
            self._pick_buttons.append(bucket_button)

        for label, action_method in self._game.get_actions().items():
            display_text, bg_color, active_bg = action_configs[label]
            button = tk.Button(
                self._pick_actions,
                text=display_text,
                bg=bg_color,
                activebackground=active_bg,
                activeforeground="#ffffff",
                command=lambda m=action_method: self._on_action(m),
                **action_style
            )
            button.pack(side="left", padx=12)
            self._action_buttons[label] = button

    def _on_action(self, action_method):
        action_method()
        self.render()

    def _on_select(self, index):
        self._game.handle_bucket_click(index)
        self.render()

    def _update_pick_button(self):
        state = "disabled" if self._game.is_won() else "normal"
        selected_index = self._game.get_selected_index()

        for i, button in enumerate(self._pick_buttons):
            if i == selected_index:
                button.config(bg=self._colors["water"], fg=self._colors["text_light"], state=state)
            else:
                button.config(bg=self._colors["text_light"], fg=self._colors["text_dark"], state=state)

    def _update_action_buttons(self):
        if self._game.is_playing():
            self._action_buttons["Empty"].config(state="normal")

            if self._game.are_all_buckets_full():
                self._action_buttons["Fill"].config(state="disabled")
            else:
                self._action_buttons["Fill"].config(state="normal")

            buckets = self._game.get_bucket_list()
            selected_bucket = buckets[self._game.get_selected_index()]
            if selected_bucket.get_water() == 0:
                self._action_buttons["Pour"].config(state="disabled")
            else:
                self._action_buttons["Pour"].config(state="normal")

            if self._game.get_is_pouring():
                self._action_buttons["Pour"].config(bg=self._colors["pouring_bg"], text="⇄ Pouring...")
            else:
                self._action_buttons["Pour"].config(bg=self._colors["pour_bg"], text="⇄ Pour")
        else:
            for button in self._action_buttons.values():
                button.config(state="disabled")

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
        color = self._colors["victory"] if self._game.is_won() else self._colors["text_light"]
        self._status_label.config(text=message, fg=color)

    def render(self):
        self._drawer.clear()
        self._drawer.draw_table(self._config.get_coordinates())
        self._drawer.draw_water(self._assess_water_coordinates())
        self._drawer.draw_bucket(
            self._config.get_bucket_rectangle_coordinates(),
            self._game.get_selected_index()
        )
        self._drawer.draw_graduations(self._config.get_bucket_graduation())
        self._update_pick_button()
        self._update_action_buttons()
        self._update_label()