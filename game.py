from bucket import Bucket


class Game:
    def __init__(self, config):
        self._config = config
        self._buckets_list = self._bucket_generation()

        self._water_target = 4
        self._moves = 0

        self._selected_index = 0

        self._is_pouring = False

    def _bucket_generation(self):
        buckets = []
        for capacity in self._config.get_capacities():
            bucket = Bucket(capacity, f"{capacity}L")
            buckets.append(bucket)
        return buckets

    def get_bucket_list(self):
        return self._buckets_list

    def get_selected_index(self):
        return self._selected_index

    def get_moves_made(self):
        return self._moves

    def get_water_target(self):
        return self._water_target

    def handle_bucket_click(self, index):
        if self._is_pouring:
            self._pour_selected_bucket(index)
            self._is_pouring = False
        else:
            self._selected_index = index
            self._is_pouring = False

    def fill_selected_bucket(self):
        self._buckets_list[self._selected_index].fill_bucket()
        self._moves += 1
        self._is_pouring = False

    def prepare_pour(self):
        self._is_pouring = True

    def _pour_selected_bucket(self, target_index):
        if target_index != self._selected_index:
            source = self._buckets_list[self._selected_index]
            target = self._buckets_list[target_index]
            source.pour_bucket(target)
            self._moves += 1

    def get_is_pouring(self):
        return self._is_pouring

    def empty_selected_bucket(self):
        self._buckets_list[self._selected_index].empty_bucket()
        self._moves += 1
        self._is_pouring = False

    def get_actions(self):
        return {
            "Fill": self.fill_selected_bucket,
            "Pour": self.prepare_pour,
            "Empty": self.empty_selected_bucket
        }

    def is_won(self):
        i = 0
        nbr_of_buckets = len(self._buckets_list)
        game_still_running = True
        game_won = False

        while i < nbr_of_buckets and game_still_running:
            bucket = self._buckets_list[i]
            if bucket.get_water() == self.get_water_target():
                game_still_running = False
                game_won = True
            i += 1

        return game_won
