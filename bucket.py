class Bucket:
    def __init__(self, capacity, name):
        self._capacity = capacity
        self._water = 0
        self._name = name

    def get_capacity(self):
        return self._capacity

    def get_water(self):
        return self._water

    def get_name(self):
        return self._name

    def fill_bucket(self):
        self._water = self.get_capacity()

    def add_water(self, amount):
        self._water += amount

    def pour_bucket(self, target_bucket, amount):
        amount = min(amount, self._water)
        no_water_yet_on_the_floor = True
        while amount > 0:
            self._water -= 1
            amount -= 1
            if target_bucket.get_water() < target_bucket.get_capacity():
                target_bucket.add_water(1)
            elif no_water_yet_on_the_floor:
                # Play water music
                no_water_yet_on_the_floor = False

    def empty_bucket(self):
        self._water = 0
