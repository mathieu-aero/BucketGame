class Drawer:
    def __init__(self, canvas, colors):
        self._canvas = canvas
        self._colors = colors

    def draw_line(self, x, y):
        self._canvas.create_line(x, y, fill='#8e5b3e', width=5)

    def draw_table(self, points):
        max_range = len(points)
        for i in range(0, max_range, 2):
            self.draw_line(points[i], points[i + 1])

    def draw_rectangle(self, top_left, bottom_right, outline_color="#95a5a6", fill_color=""):
        self._canvas.create_rectangle(top_left, bottom_right, outline=outline_color, fill=fill_color, width=3)

    def draw_bucket(self, buckets_coordinates, selected_index=None):
        for i, (top_left, bottom_right) in enumerate(buckets_coordinates):
            outline = self._colors["bucket_selected"] if i == selected_index else self._colors["bucket_outline"]
            self.draw_rectangle(top_left, bottom_right, outline_color=outline)

    def draw_text(self, position, text, color="#bdc3c7"):
        self._canvas.create_text(position, text=text, fill=color, font=("Arial", 10))

    def draw_graduations(self, graduations):
        for start, end, text_pos, label in graduations:
            self._canvas.create_line(start, end, fill="#95a5a6", width=2)
            self.draw_text(text_pos, label)

    def clear(self):
        self._canvas.delete("all")

    def draw_water(self, water_coordinates):
        for coordinates in water_coordinates:
            top_left, bottom_right = coordinates
            color = "#3498db"
            self.draw_rectangle(top_left, bottom_right, fill_color=color)
