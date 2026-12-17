class Config:
    def __init__(self, root):
        self._screen_width = root.winfo_screenwidth()
        self._screen_height = root.winfo_screenheight()

        self._window_width = self._screen_width // 2
        self._window_height = self._screen_height // 2

        self._canvas_width = self._window_width
        self._canvas_height = self._window_height * 0.7

        self._y_table = self._canvas_height * 0.85

        self._px_per_liter = 22

        self._bucket_width = 80
        self._capacities = [8, 5, 3]
        self._bucket_x_position = [self._canvas_width * 0.25, self._canvas_width * 0.50, self._canvas_width * 0.75]
        self._bucket_coordinates = []

        root.geometry(f"{self._window_width}x{self._window_height}+0+0")
        root.title("Bucket game")

        self._points = self._compute_table_coordinates()
        self._compute_bucket_coordinates()
        self._bucket_graduation = self._compute_graduation_coordinates()

    def _compute_table_coordinates(self):
        x_left_side_table = 20
        x_right_side_table = self._window_width - 20

        a = x_left_side_table, self._y_table
        b = x_right_side_table, self._y_table

        x_left_leg = x_left_side_table + 20
        x_right_side_leg = x_right_side_table - 20
        y_upper_leg = self._y_table
        y_lower_leg = self._canvas_height

        c = x_left_leg, y_upper_leg
        d = x_left_leg, y_lower_leg

        e = x_right_side_leg, y_upper_leg
        f = x_right_side_leg, y_lower_leg

        return [a, b, c, d, e, f]

    def _compute_bucket_coordinates(self):
        half_width = self._bucket_width // 2
        for x_pos, capacity in zip(self._bucket_x_position, self._capacities):
            top_left = x_pos - half_width, self._y_table - capacity * self._px_per_liter
            bottom_right = x_pos + half_width, self._y_table
            self._bucket_coordinates.append((top_left, bottom_right))

    def _compute_graduation_coordinates(self):
        graduation = []
        half_bucket_width = self._bucket_width // 2

        for x_bucket_position, capacity in zip(self._bucket_x_position, self._capacities):
            x_bucket_left = x_bucket_position - half_bucket_width
            for liter in range(1, capacity + 1):
                y_bucket_left_graduation = self._y_table - liter * self._px_per_liter
                start = x_bucket_left, y_bucket_left_graduation
                end = x_bucket_left + 12, y_bucket_left_graduation
                text_graduation_position = x_bucket_left - 12, y_bucket_left_graduation
                graduation.append((start, end, text_graduation_position, str(liter)))
        return graduation

    def get_window_width(self):
        return self._window_width

    def get_window_height(self):
        return self._window_height

    def get_canvas_height(self):
        return self._canvas_height

    def get_y_table(self):
        return self._y_table

    def get_px_liter(self):
        return self._px_per_liter

    def get_bucket_width(self):
        return self._bucket_width

    def get_bucket_x_position(self):
        return self._bucket_x_position

    def get_bucket_rectangle_coordinates(self):
        return self._bucket_coordinates

    def get_bucket_graduation(self):
        return self._bucket_graduation

    def get_coordinates(self):
        return self._points

    def get_capacities(self):
        return self._capacities

    def get_water_rectangle_coordinates(self, water_levels):
        water_rectangle_coordinates = []
        for pos, water_level in zip(self._bucket_x_position, water_levels):
            if water_level > 0:
                x1 = pos - self._bucket_width // 2
                y1 = self._y_table - self._px_per_liter * water_level

                x2 = pos + self._bucket_width // 2
                y2 = self._y_table
                water_rectangle_coordinates.append(((x1, y1), (x2, y2)))

        return water_rectangle_coordinates
