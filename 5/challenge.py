import itertools

fresh_file_path = 'fresh.txt'
available_file_path = 'available.txt'

class FreshChecker():
    def __init__(self, fresh, available):
        self.fresh_ranges = fresh
        self.available = available

    def is_fresh(self, ingredient):
        return any(ingredient in fresh_range for fresh_range in self.fresh_ranges)

    def filter_fresh(self):
        return [ingredient for ingredient in self.available if self.is_fresh(ingredient)]

    def merge(self, rng: range, ranges: list[range]):
        print('============================================================')
        print(rng)
        print(ranges)
        for r in ranges:
            if rng.start < r.start < r.stop < rng.stop:
                r = rng
            elif r.start < rng.start < rng.stop < rng.stop:
                pass
            elif rng.start < r.start < rng.stop < r.stop:
                r = range(rng.start, r.stop)
            elif r.start < rng.start < r.stop < rng.stop:
                r = range(r.start, rng.stop)
            elif r.start < r.stop < rng.start < rng.stop or rng.start < rng.stop < r.start < r.stop:
                ranges.append(rng)
                continue
        else:
            ranges.append(rng)

    def get_all_freshes(self):
        processed_ranges = []
        for rng in self.fresh_ranges:
            self.merge(rng, processed_ranges)
        return processed_ranges


fresh_ingredients = []
with open(fresh_file_path, 'r') as file:
    lines = [line.strip().split('-') for line in file]
    fresh_ingredients = [range(int(start), int(end) + 1) for [start, end] in lines]

available_ingredients = []
with open(available_file_path, 'r') as file:
    available_ingredients = [int(line.strip()) for line in file]

checker = FreshChecker(fresh_ingredients, available_ingredients)
# print(len(checker.filter_fresh()))
print(checker.get_all_freshes())
