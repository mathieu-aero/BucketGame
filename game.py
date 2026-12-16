from bucket import Bucket

class Game:
    def __init__(self, config):
        self._config = config
        self._buckets_list = self._bucket_generation()

        self._water_target = 4
        self._moves = 0

        self._selected_index = 0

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

    def select_bucket(self, index):
        self._selected_index = index

    def fill_selected_bucket(self):
        self._buckets_list[self._selected_index].fill_bucket()
        self._moves += 1

    def pour_selected_bucket(self, target_index, amount):
        if target_index != self._selected_index:
            source = self._buckets_list[self._selected_index]
            target = self._buckets_list[target_index]
            source.pour_bucket(target, amount)
            self._moves += 1


        self._buckets_list[self._selected_index].pour_bucket()

    def empty_selected_bucket(self):
        self._buckets_list[self._selected_index].empty_bucket()
        self._moves += 1

    def get_actions(self):
        return {
            "Fill": self.fill_selected_bucket,
            "Pour": self.pour_selected_bucket,
            "Empty": self.empty_selected_bucket
        }

    def is_won(self):
        i = 0
        nbr_of_buckets = len(self._buckets_list)
        game_still_running = True

        while i < nbr_of_buckets and game_still_running:
            bucket = self._buckets_list[i]
            if bucket.get_water() == self.get_water_target():
                game_still_running = False
            i += 1

        return game_still_running









