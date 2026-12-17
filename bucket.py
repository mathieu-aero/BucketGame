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

    def pour_bucket(self, target_bucket):
        while self._water > 0 and target_bucket.get_water() < target_bucket.get_capacity():
            self._water -= 1
            target_bucket.add_water(1)

    def empty_bucket(self):
        self._water = 0
